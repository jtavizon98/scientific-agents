#!/usr/bin/env python3
"""Check or format explicitly named LaTeX sources with latexindent rules.

Checks, per run: duplicate bibliography keys and shorthands across the shared
library, `\\addbibresource` targets that do not resolve to a file in that
library, hand-written `thebibliography` blocks, and formatting drift against the
latexindent config. Formatting is refused, and the source left unchanged, when
it would change a word, a comment, a paragraph break, the body of a verbatim
environment or inline verbatim command, or the space after a control space, or
when the source uses a listing environment defined under the root
(`\\newtcblisting`, `\\lstnewenvironment`, `\\newminted`,
`\\DefineVerbatimEnvironment`, or an environment built on
`\\VerbatimEnvironment`) that the config does not keep verbatim.
`--format-stdin` applies the same rules to LaTeX read from standard input and
writes the result to standard output, for editors. `--forbid-path PREFIX` flags any library entry or source that
cites a path inside a folder below PREFIX, such as a working-session folder.
`--quantities` also flags likely raw quantities. `--urls` flags every web
address a source prints (`\\url`, `\\href`) that is not the `url` of an entry in
the library or in a bibliography file the source loads: a page the text relies
on is a source, and a source is a bibliography entry.

The quantity scan reports likely omissions, not semantic proof of compliance.
Review identifiers, source pinpoints and algebra separately.
"""
import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def check_library(bib_dir):
    keys = {}
    labels = {}
    failures = 0
    for path in sorted(bib_dir.rglob('*.bib')):
        text = path.read_text()
        for key in re.findall(r'^@\w+\{([^,]+),', text, re.M):
            if key in keys:
                print('DUPLICATE BIBLIOGRAPHY KEY', key, keys[key], path)
                failures += 1
            keys[key] = path
        for label in re.findall(r'^\s*shorthand\s*=\s*\{([^}]+)\}', text, re.M):
            if label in labels:
                print('DUPLICATE SHORTHAND', label, labels[label], path)
                failures += 1
            labels[label] = path
    return failures


def forbidden_paths(path, text, prefixes):
    """Count citations of a path inside a folder below one of prefixes."""
    failures = 0
    for prefix in prefixes:
        for match in re.finditer(re.escape(prefix.rstrip('/') + '/') + r'[^/\s{}`]+/', text):
            print('FORBIDDEN PATH', path, match.group(0))
            failures += 1
    return failures


def bibliography_urls(paths):
    """The `url` field values of every entry in the given .bib files, without a trailing slash."""
    urls = set()
    for path in paths:
        urls.update(url.strip().rstrip('/') for url in
                    re.findall(r'^\s*url\s*=\s*[{"]([^}"]+)[}"]', path.read_text(), re.M | re.I))
    return urls


def uncited_urls(text, known):
    """Web addresses printed with \\url or \\href, outside comments, that no bibliography entry holds."""
    text = re.sub(r'(?<!\\)%.*', '', text)
    printed = re.findall(r'\\(?:url|href)\s*\{\s*(https?://[^}\s]+)\s*\}', text)
    return [url for url in dict.fromkeys(printed) if url.replace('\\', '').rstrip('/') not in known]


def latexindent_settings(root):
    """The project's latexindent settings: <root>/latexindent.yaml, else <root>/latex/latexindent.yaml."""
    for candidate in (root/'latexindent.yaml', root/'latex'/'latexindent.yaml'):
        if candidate.is_file():
            return candidate.resolve()
    return None


def verbatim_environments(config):
    """Environments latexindent keeps verbatim: its defaults plus those the settings file lists."""
    names = {'verbatim', 'lstlisting', 'minted'}
    block = re.search(r'^verbatimEnvironments:\n((?:[ \t]+.*\n?)*)', config.read_text() if config else '', re.M)
    if block:
        names |= set(re.findall(r'^\s+(\S+):\s*1\s*$', block.group(1), re.M))
    return names


def uncommented(text):
    return re.sub(r'(?<!\\)%.*', '', text)


def braced(text, start):
    """The contents of the brace group whose opening brace ends at start."""
    depth, i = 1, start
    while i < len(text) and depth:
        if text[i] == '\\':
            i += 2
            continue
        depth += {'{': 1, '}': -1}.get(text[i], 0)
        i += 1
    return text[start:i - 1]


LISTING = re.compile(r'\\(?:lstnewenvironment|newtcblisting|DeclareTCBListing|NewTCBListing|RenewTCBListing'
                     r'|DefineVerbatimEnvironment|RecustomVerbatimEnvironment)\*?\s*(?:\[[^\]]*\]\s*)?'
                     r'\{\s*([^}\s]+)\s*\}')
MINTED = re.compile(r'\\newminted\s*(?:\[\s*([^\]\s]*)\s*\])?\s*\{\s*([^}\s]+)\s*\}')
ENVIRONMENT = re.compile(r'\\(?:(?:re)?newenvironment\*?\s*\{\s*([^}\s]+)\s*\}(?:\s*\[[^\]]*\]){0,2}'
                         r'|(?:New|Renew|Provide|Declare)DocumentEnvironment\s*\{\s*([^}\s]+)\s*\}\s*\{[^}]*\})\s*\{')


def listing_definitions(text):
    """Names of environments whose body the text defines as verbatim."""
    text = uncommented(text)
    names = set(LISTING.findall(text))
    names |= {name or language + 'code' for name, language in MINTED.findall(text)}
    names |= {m.group(1) or m.group(2) for m in ENVIRONMENT.finditer(text)
              if r'\VerbatimEnvironment' in braced(text, m.end())}
    return names


def project_listings(root):
    """Listing environments defined in any .tex, .sty or .cls file under root, outside hidden folders."""
    names = set()
    for folder, subfolders, files in os.walk(root):
        subfolders[:] = [name for name in subfolders if not name.startswith('.')]
        for name in files:
            if name.endswith(('.tex', '.sty', '.cls')):
                names |= listing_definitions(Path(folder, name).read_text(errors='replace'))
    return names


def undeclared_listings(text, listings, verbatim):
    """Listing environments the text uses that latexindent would format as prose."""
    used = re.findall(r'\\begin\s*\{\s*([^}\s]+)\s*\}', uncommented(text))
    return [name for name in dict.fromkeys(used) if name in listings | listing_definitions(text)
            and name not in verbatim]


INLINE_VERBATIM = re.compile(r'\\(?:verb|Verb|lstinline|path|mintinline\s*\{[^}]*\})\*?\s*(?:\[[^\]]*\])?'
                             r'(?:\{[^{}]*\}|([^\w\s{])(?:(?!\1).)*\1)')


def literal_text(text, verbatim):
    """Verbatim environment bodies and inline verbatim commands, whose spaces and line breaks are content."""
    names = '|'.join(re.escape(name) for name in sorted(verbatim, key=len, reverse=True))
    environments = re.findall(r'\\begin\{(' + names + r')\}(.*?)\\end\{\1\}', text, re.S)
    return environments, [match.group(0) for match in INLINE_VERBATIM.finditer(text)]


def control_spaces(text):
    """Whether each control space (backslash then whitespace) is followed by a further space token."""
    return [(w[0] != '\n' and len(w) > 1) or '\n' in w[1:]
            for w in re.findall(r'(?<!\\)(?:\\\\)*\\(\s+)', text)]


def tex_reads_the_same(before, after, verbatim=frozenset()):
    """Formatting may change only indentation and line breaks between words.

    The words, comments and paragraph breaks must match, as must verbatim bodies
    (byte for byte) and control spaces."""
    def comments(text):
        return sorted(c.strip() for c in re.findall(r'(?<!\\)%.*', text))

    def paragraphs(text):
        return [words for words in (p.split() for p in re.split(r'\n(?:[ \t]*\n)+', text)) if words]
    return (paragraphs(before) == paragraphs(after) and comments(before) == comments(after)
            and literal_text(before, verbatim) == literal_text(after, verbatim)
            and control_spaces(before) == control_spaces(after))


def run_latexindent(text, config, lines=None):
    with tempfile.TemporaryDirectory(prefix='latexindent-') as scratch:
        command = ['latexindent', '-m', '-c=' + scratch]
        if config:
            command.append('-l=' + str(config))
        if lines:
            command += ['--lines', lines]
        result = subprocess.run(command + ['-'], input=text, env={**os.environ, 'HOME': scratch},
                                text=True, capture_output=True, check=True)
    if text.strip() and not result.stdout.strip():
        raise RuntimeError(f'latexindent returned nothing: {result.stderr[:200]}')
    return result.stdout


def format_safely(text, config, listings, verbatim, lines=None):
    """The formatted text and the reasons, if any, it must not replace the original."""
    problems = [('LISTING NOT VERBATIM IN LATEXINDENT SETTINGS', name)
                for name in undeclared_listings(text, listings, verbatim)]
    after = run_latexindent(text, config, lines)
    if after != text and (problems or not tex_reads_the_same(text, after, verbatim)):
        problems.append(('UNSAFE FORMAT, LEFT UNCHANGED', ''))
    return after, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='apply source formatting')
    parser.add_argument('--quantities', action='store_true', help='also flag likely raw quantities')
    parser.add_argument('--urls', action='store_true',
                        help='also fail on a printed web address with no bibliography entry')
    parser.add_argument('--root', type=Path, default=Path.cwd(),
                        help='directory the sources must lie under (default: current directory)')
    parser.add_argument('--bib-dir', type=Path,
                        help='shared bibliography library (default: <root>/bib if it exists); '
                             '\\addbibresource targets must resolve to files inside it. '
                             'Without a library they only need to exist.')
    parser.add_argument('--latexindent-config', type=Path,
                        help='latexindent settings file (default: <root>/latexindent.yaml, else '
                             '<root>/latex/latexindent.yaml, else latexindent defaults)')
    parser.add_argument('--forbid-path', action='append', default=[], metavar='PREFIX',
                        help='fail when the library or a source cites a path inside a folder below PREFIX '
                             '(repeatable; for example working-session records)')
    parser.add_argument('--format-stdin', action='store_true',
                        help='format LaTeX from standard input to standard output under the same '
                             'refusal rules; exit 1 with the reasons on standard error instead')
    parser.add_argument('--lines', metavar='FIRST-LAST',
                        help='with --format-stdin, format only these lines (latexindent --lines)')
    parser.add_argument('sources', nargs='*', type=Path)
    args = parser.parse_args()
    if args.format_stdin == bool(args.sources) or (args.lines and not args.format_stdin):
        parser.error('give sources, or --format-stdin (optionally with --lines) and no sources')
    root = args.root.resolve(strict=True)
    bib_dir = args.bib_dir or (root/'bib' if (root/'bib').is_dir() else None)
    if bib_dir is not None:
        bib_dir = bib_dir.resolve(strict=True)
    if args.latexindent_config and not args.latexindent_config.is_file():
        parser.error(f'latexindent config not found: {args.latexindent_config}')
    config = args.latexindent_config.resolve() if args.latexindent_config else latexindent_settings(root)
    verbatim = verbatim_environments(config)
    listings = project_listings(root)
    if args.format_stdin:
        text = sys.stdin.read()
        after, problems = format_safely(text, config, listings, verbatim, args.lines)
        if problems:
            sys.exit('\n'.join(f'{kind} {detail}'.strip() for kind, detail in problems))
        sys.stdout.write(after)
        return
    failures = check_library(bib_dir) if bib_dir else 0
    if bib_dir and args.forbid_path:
        for path in sorted(bib_dir.rglob('*.bib')):
            failures += forbidden_paths(path.relative_to(root) if path.is_relative_to(root) else path,
                                        path.read_text(), args.forbid_path)
    library = sorted(bib_dir.rglob('*.bib')) if bib_dir else []
    for source in args.sources:
        source = source.resolve(strict=True)
        source.relative_to(root)
        if source.suffix != '.tex':
            parser.error(f'expected a .tex source: {source}')
        name = source.relative_to(root)
        before = source.read_text()
        loaded = []
        for resource in re.findall(r'\\addbibresource\{([^}]+)\}', before):
            target = (source.parent/resource).resolve()
            if not target.is_file() or (bib_dir and not target.is_relative_to(bib_dir)):
                print('INVALID SHARED RESOURCE', name, resource)
                failures += 1
            elif target.is_file():
                loaded.append(target)
        if args.urls:
            for url in uncited_urls(before, bibliography_urls({*library, *loaded})):
                print('URL WITHOUT BIBLIOGRAPHY ENTRY', name, url)
                failures += 1
        failures += forbidden_paths(name, before, args.forbid_path)
        if r'\begin{thebibliography}' in before:
            print('HANDWRITTEN BIBLIOGRAPHY', name)
            failures += 1
        after, problems = format_safely(before, config, listings, verbatim)
        for kind, detail in problems:
            print(f'{kind} {name} {detail}'.rstrip())
            failures += 1
        if problems:
            after = before
        elif after != before:
            if args.write:
                source.write_text(after)
                print('formatted', name)
            else:
                print('NEEDS FORMAT', name)
                failures += 1
        if args.quantities:
            body = re.sub(r'\\begin\{(lstlisting|verbatim|minted|tikzpicture)\}.*?\\end\{\1\}', '', after, flags=re.S)
            body = body.split(r'\begin{document}', 1)[-1]
            for number, line in enumerate(body.splitlines(), 1):
                if re.search(r'(?<![\w.])\d+(?:\.\d+)?\\%|\d(?:~|\\,| )+(?:GeV|TeV|MeV|pb|fb)\b|\\mathrm\{(?:GeV|TeV|MeV|pb|fb)\}|-\\(?:SI|num)\{-', line):
                    print(f'REVIEW QUANTITY {name} body:{number}: {line.strip()}')
                    failures += 1
    raise SystemExit(bool(failures))


if __name__ == '__main__':
    main()
