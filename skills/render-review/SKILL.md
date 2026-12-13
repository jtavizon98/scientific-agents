---
name: render-review
description: Check a rendered PDF report or plotbook mechanically before visual review, then prepare a bounded visual-review request. Use before sending any composed PDF to a reviewer or reader, and when revising pages that already passed review.
---

# Render review

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/render-review.md`, then `.agents/prefs/render-review.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Read [the procedure](references/workflow.md). Run `scripts/render_gate.py`
from this skill with the project's Python environment. The gate needs Python
3.10+, Pillow, and the MuPDF and Poppler command-line tools. Build the PDF
with the project's toolchain
(e.g. TeX). See [dependencies](references/workflow.md#dependencies-and-policy-tuning).

1. Build the exact delivery PDF. Retain the TeX log and, when citing, the
   Biber log.
2. Run `gate` with applicable inputs: printed-value manifest, page map and
   plan, previous manifest for reuse, `--required-text` for text each figure
   page needs, `--forbid-text` for settled or superseded wording, and
   `--status` for the study status record. Record exceptions in an applicability
   contract. Missing inputs leave checks `not_assessed`. For slides and
   posters add `--profile slides`.
3. Fix every `blocked` finding in its owning source, rebuild and rerun. Waivers
   require an approval line from the named `--approver` in session `STATE.md`.
4. Dispatch [visual review](references/visual-review.md) only from
   `ready_for_review`, with reading tasks, reference rasters and pages flagged
   by the diff. Confirm pixel access or mark the pages `not_assessed`.

Assess reading tasks and scientific correctness separately from the gate.
