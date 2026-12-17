import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "skills" / "report-writing" / "scripts" / "check_report_sources.py"
spec = importlib.util.spec_from_file_location("check_report_sources", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

pytestmark = pytest.mark.skipif(shutil.which("latexindent") is None, reason="needs latexindent")

TEX = "\\documentclass{article}\n\\addbibresource{BIB}\n\\begin{document}\nText.\n\\end{document}\n"


def tex_with(bib):
    return TEX.replace("BIB", bib)


def run(root, *args):
    return subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), *args],
                          text=True, capture_output=True)


def project(tmp_path, tex=tex_with("bib/lib.bib"), bib="@book{a,\n title={A},\n shorthand={A}\n}\n"):
    (tmp_path / "bib").mkdir()
    (tmp_path / "bib" / "lib.bib").write_text(bib)
    (tmp_path / "report.tex").write_text(tex)
    return tmp_path / "report.tex"


def formatted(tmp_path):
    """Return a source latexindent leaves unchanged."""
    src = project(tmp_path)
    run(tmp_path, "--write", str(src))
    return src


def test_clean_source_passes(tmp_path):
    src = formatted(tmp_path)
    result = run(tmp_path, str(src))
    assert result.returncode == 0, result.stdout + result.stderr


def test_unresolved_resource_and_duplicate_key_fail(tmp_path):
    src = project(tmp_path, tex=tex_with("bib/missing.bib"),
                  bib="@book{a,\n title={A}\n}\n@book{a,\n title={B}\n}\n")
    result = run(tmp_path, str(src))
    assert result.returncode == 1
    assert "DUPLICATE BIBLIOGRAPHY KEY a" in result.stdout
    assert "INVALID SHARED RESOURCE" in result.stdout


def test_resource_outside_library_fails(tmp_path):
    (tmp_path / "other.bib").write_text("@book{b,\n title={B}\n}\n")
    src = project(tmp_path, tex=tex_with("other.bib"))
    result = run(tmp_path, str(src))
    assert "INVALID SHARED RESOURCE" in result.stdout


def test_handwritten_bibliography_and_quantity_flagged(tmp_path):
    body = "\\begin{thebibliography}{1}\\end{thebibliography}\nA cut at 25 GeV.\n"
    src = project(tmp_path, tex=tex_with("bib/lib.bib").replace("Text.\n", body))
    result = run(tmp_path, "--quantities", str(src))
    assert "HANDWRITTEN BIBLIOGRAPHY" in result.stdout
    assert "REVIEW QUANTITY" in result.stdout


def test_omitted_sources_is_a_usage_error(tmp_path):
    result = run(tmp_path)
    assert result.returncode == 2
    assert "sources" in result.stderr


def test_source_outside_root_is_rejected(tmp_path):
    root = tmp_path / "root"
    root.mkdir()
    outside = tmp_path / "x.tex"
    outside.write_text(tex_with("x.bib"))
    result = run(root, str(outside))
    assert result.returncode != 0


def test_without_library_resources_only_need_to_exist(tmp_path):
    (tmp_path / "refs.bib").write_text("@book{a,\n title={A}\n}\n")
    src = tmp_path / "report.tex"
    src.write_text(tex_with("refs.bib"))
    run(tmp_path, "--write", str(src))
    assert run(tmp_path, str(src)).returncode == 0
    src.write_text(tex_with("nope.bib"))
    assert "INVALID SHARED RESOURCE" in run(tmp_path, str(src)).stdout


def test_forbidden_path_flags_session_records_but_not_the_archive_index(tmp_path):
    src = formatted(tmp_path)
    (tmp_path / "bib" / "lib.bib").write_text(
        "@misc{a,\n howpublished={\\nolinkurl{work/sessions/2026-01-01-x/RESULT.md}}\n}\n"
        "@misc{b,\n howpublished={\\nolinkurl{work/sessions/ARCHIVE.md}}\n}\n")
    result = run(tmp_path, "--forbid-path", "work/sessions", str(src))
    assert result.returncode == 1
    assert result.stdout.count("FORBIDDEN PATH") == 1, result.stdout
    assert run(tmp_path, str(src)).returncode == 0


def test_printed_url_needs_a_bibliography_entry_only_when_asked(tmp_path):
    bib = "@online{page,\n title={Page},\n url={https://example.org/page/}\n}\n"
    body = "See \\url{https://example.org/page} and \\href{https://example.org/other}{the other page}.\n% \\url{https://example.org/commented}"
    src = project(tmp_path, TEX.replace("BIB", "bib/lib.bib").replace("Text.", body), bib)
    run(tmp_path, "--write", str(src))
    assert run(tmp_path, str(src)).returncode == 0
    result = run(tmp_path, "--urls", str(src))
    assert result.returncode == 1
    assert result.stdout.count("URL WITHOUT BIBLIOGRAPHY ENTRY") == 1
    assert "https://example.org/other" in result.stdout


GUIDE_SETTINGS = Path(__file__).parents[1] / "docs" / "guide" / "latexindent.yaml"


def test_handbook_settings_wrap_prose_at_80_without_changing_what_tex_reads(tmp_path):
    words = "the measured yield of $t\\bar{t} + W$ events at \\SI{13}{\\tera\\electronvolt} is stable " * 3
    literal = "Run \\verb*|a  b| and \\mintinline{py}|c  d| " + words + "\n"
    body = ("\\begin{abstract}\n" + words + "\n\\end{abstract}\n\n"
            "Opening " + words + "% keep this comment here\nclosing words after the comment.\n\n"
            "\\begin{itemize}\n  \\item " + words + "\n\\end{itemize}\n\n" + literal +
            "\\begin{lstlisting}\nsetupATLAS\nlsetup rucio\n\\end{lstlisting}\n"
            "\\begin{verbatim*}\nfoo  bar\nbaz\n\\end{verbatim*}\n")
    src = project(tmp_path, TEX.replace("BIB", "bib/lib.bib").replace("Text.", body))
    before = src.read_text()
    config = ("--latexindent-config", str(GUIDE_SETTINGS))
    assert run(tmp_path, *config, "--write", str(src)).returncode == 0
    after = src.read_text()
    assert run(tmp_path, *config, str(src)).returncode == 0, "formatting is not stable"
    assert after.split() == before.split()
    assert max(map(len, after.splitlines())) <= 80, after
    assert "stable % keep this comment here\n" in after
    assert "\\verb*|a  b|" in after and "\\mintinline{py}|c  d|" in after
    assert "\nsetupATLAS\nlsetup rucio\n" in after and "\nfoo  bar\nbaz\n" in after


def test_listing_defined_in_another_file_must_be_kept_verbatim(tmp_path):
    (tmp_path / "preamble.tex").write_text("\\newtcblisting[auto counter]{shell}{}\n")
    body = "\\begin{shell}\nsetupATLAS\nlsetup rucio\n\\end{shell}\n\nText that   needs formatting.\n"
    src = project(tmp_path, TEX.replace("BIB", "bib/lib.bib").replace("Text.", body))
    before = src.read_text()
    result = run(tmp_path, "--latexindent-config", str(GUIDE_SETTINGS), "--write", str(src))
    assert result.returncode == 1
    assert "LISTING NOT VERBATIM IN LATEXINDENT SETTINGS report.tex shell" in result.stdout
    assert src.read_text() == before
    (tmp_path / "latex").mkdir()
    (tmp_path / "latex" / "latexindent.yaml").write_text(
        GUIDE_SETTINGS.read_text().replace("  alltt: 1\n", "  alltt: 1\n  shell: 1\n"))
    run(tmp_path, "--write", str(src))
    assert run(tmp_path, str(src)).returncode == 0
    assert "\nsetupATLAS\nlsetup rucio\n" in src.read_text()


@pytest.mark.parametrize("before, after", [
    ("\\item Short%\n  glued\n", "\\item Short\n  %\n  glued\n"),        # glued word split
    ("A \\verb|x  y| b\n", "A \\verb|x y| b\n"),                          # inline verbatim
    ("\\begin{verbatim}\nx  y\n\\end{verbatim}\n", "\\begin{verbatim}\nx y\n\\end{verbatim}\n"),
    ("A\\  b\n", "A\\ b\n"),                                               # control space then space
    ("One paragraph.\n\nAnother one.\n", "One paragraph. Another one.\n"),
])
def test_guard_refuses_changes_tex_reads_differently(before, after):
    assert not checker.tex_reads_the_same(before, after, {"verbatim"})


def test_guard_accepts_rewrapping_and_indentation():
    before = "Some words that\nwrap %  note\n\\begin{itemize}\n\\item more   words\n\\end{itemize}\n"
    after = "Some words that wrap %  note\n\\begin{itemize}\n  \\item more words\n\\end{itemize}\n"
    assert checker.tex_reads_the_same(before, after, {"verbatim"})


def test_format_stdin_writes_safe_output_and_refuses_unsafe(tmp_path):
    def fmt(text):
        return subprocess.run([sys.executable, str(SCRIPT), "--root", str(tmp_path), "--latexindent-config",
                               str(GUIDE_SETTINGS), "--format-stdin"], input=text, text=True, capture_output=True)
    safe = fmt("Text " + "word " * 30 + "\n")
    assert safe.returncode == 0 and max(map(len, safe.stdout.splitlines())) <= 80
    unsafe = fmt("\\begin{itemize}\n  \\item Short%\n  glued\n\\end{itemize}\n")
    assert unsafe.returncode == 1 and unsafe.stdout == ""
    assert "UNSAFE FORMAT, LEFT UNCHANGED" in unsafe.stderr
