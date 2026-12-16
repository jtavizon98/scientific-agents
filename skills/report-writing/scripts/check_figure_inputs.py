"""Compare a final TeX recorder file with the planned external graphics."""

import argparse
import hashlib
import json
from pathlib import Path

GRAPHICS = {".pdf", ".png", ".jpg", ".jpeg", ".eps", ".jb2", ".jbig2"}


def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def check(fls, pdf, figures):
    lines = fls.read_text().splitlines()
    if not lines or not lines[0].startswith("PWD "):
        raise ValueError("missing recorder working directory")
    root = Path(lines[0][4:])
    if not root.is_absolute() or not root.is_dir():
        raise ValueError("invalid recorder working directory")
    opened, outputs = set(), set()
    for line in lines[1:]:
        kind, _, name = line.partition(" ")
        if kind not in {"INPUT", "OUTPUT"} or not name.strip():
            raise ValueError(f"invalid recorder entry: {line!r}")
        path = root / name
        if kind == "OUTPUT" and path.suffix.lower() == ".pdf":
            outputs.add(path.resolve())
        if kind == "INPUT" and path.suffix.lower() in GRAPHICS:
            opened.add(path.resolve())

    pdf = pdf.resolve(strict=True)
    with pdf.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise ValueError(f"invalid PDF: {pdf}")
        stream.seek(max(0, pdf.stat().st_size - 1024))
        if not stream.read().rstrip().endswith(b"%%EOF"):
            raise ValueError(f"incomplete PDF: {pdf}")
    if outputs != {pdf}:
        raise ValueError(f"expected output {pdf}, recorder lists {sorted(map(str, outputs))}")
    expected = {p.resolve(strict=True) for p in figures}
    if not expected or any(p.suffix.lower() not in GRAPHICS for p in figures):
        raise ValueError("supply the complete list of supported graphics")
    errors = []
    for path in sorted(expected - opened):
        errors.append(f"not recorded: {path}")
    for path in sorted(opened - expected):
        errors.append(f"unexpected input: {path}")
    for path in sorted(opened):
        if path.stat().st_mtime_ns > pdf.stat().st_mtime_ns:
            errors.append(f"input newer than PDF: {path}")
    return {
        "pdf": str(pdf), "pdf_sha256": digest(pdf), "recorder_sha256": digest(fls),
        "inputs": {str(p): digest(p) for p in sorted(opened | expected)},
        "recorded": sorted(map(str, opened)), "expected": sorted(map(str, expected)),
        "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fls", type=Path, required=True)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("figures", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        result = check(args.fls, args.pdf, args.figures)
    except (OSError, ValueError, RuntimeError) as error:
        result = {"errors": [str(error)]}
    result["ok"] = not result["errors"]
    print(json.dumps(result, indent=2))
    return int(not result["ok"])


if __name__ == "__main__":
    raise SystemExit(main())
