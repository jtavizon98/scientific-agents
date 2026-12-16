"""Synthetic recorder cases and a real pdfLaTeX shadowing regression."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/report-writing/scripts/check_figure_inputs.py"


def run(*args, expected=0):
    result = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
    assert result.returncode == expected, result.stdout + result.stderr
    if expected != 2:
        data = json.loads(result.stdout)
        assert data["ok"] == (expected == 0)
        return data


def test_recorder_contract(tmp_path):
    fig = tmp_path / "figure one.png"
    fig.write_bytes(b"planned")
    pdf = tmp_path / "out.pdf"
    pdf.write_bytes(b"%PDF-1.4\n%%EOF\n")
    fls = tmp_path / "out.fls"
    args = ["--fls", fls, "--pdf", pdf]
    run(*args, expected=2)
    run("--pdf", pdf, fig, expected=2)
    run("--fls", fls, fig, expected=2)
    run(*args, fig, expected=1)
    valid = f"PWD {tmp_path}\nINPUT {fig.name}\nOUTPUT out.pdf\n"
    for bad in ["", valid.split("\n", 1)[1], valid.replace("out.pdf", "other.pdf"),
                valid + "INPUT missing.jpg\n", valid + "INPUT \n", valid.split("OUTPUT")[0]]:
        fls.write_text(bad)
        run(*args, fig, expected=1)
    fls.write_text(valid)
    result = run(*args, fig)
    assert result["inputs"][str(fig)] == hashlib.sha256(b"planned").hexdigest()
    newer = pdf.stat().st_mtime + 10
    os.utime(fig, (newer, newer))
    assert "newer than PDF" in run(*args, fig, expected=1)["errors"][0]
    run(*args, tmp_path / "missing.pdf", expected=1)
    extra = tmp_path / "other.jpg"
    extra.write_bytes(b"other")
    run(*args, fig, extra, expected=1)
    fls.write_text(valid + "INPUT other.jpg\n")
    assert "unexpected input" in run(*args, fig, expected=1)["errors"][0]
    pdf.write_bytes(b"%PDF-1.4")
    assert "incomplete PDF" in run(*args, fig, expected=1)["errors"][0]


@pytest.mark.skipif(not all(map(shutil.which, ["pdflatex", "pdftotext"])), reason="needs TeX and Poppler")
def test_shadow_and_recovery(tmp_path):
    def build(body, out):
        source = tmp_path / "report.tex"
        source.write_text(r"\documentclass{article}\usepackage{graphicx}\begin{document}"
                          + body + r"\end{document}")
        subprocess.run(["pdflatex", "-recorder", "-halt-on-error", "-interaction=batchmode",
                        f"-output-directory={out}", source.name], cwd=tmp_path, check=True)
        return tmp_path / out / "report.pdf"

    (tmp_path / "figures").mkdir()
    shadow = tmp_path / "build/figures/a.pdf"
    shadow.parent.mkdir(parents=True)
    figure = tmp_path / "figures/a.pdf"
    build("old", ".").rename(shadow)
    build("current", ".").rename(figure)
    for mark, status in [("old", 1), ("current", 0)]:
        pdf = build(r"\includegraphics[width=6cm]{figures/a.pdf}", "build")
        assert mark in subprocess.check_output(["pdftotext", pdf, "-"], text=True)
        data = run("--fls", pdf.with_suffix(".fls"), "--pdf", pdf, figure, expected=status)
        assert data["recorded"] == [str(shadow if status else figure)]
        if status:
            shadow.rename(tmp_path / "superseded.pdf")
