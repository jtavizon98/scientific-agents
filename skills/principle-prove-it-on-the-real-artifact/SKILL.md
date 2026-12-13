---
name: principle-prove-it-on-the-real-artifact
description: Apply when you are about to call work done, and the evidence is a dry run, a proxy or a self-report instead of the produced output.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/principle-prove-it-works/SKILL.md
  adapted-for: scientific work
---

# Prove it on the real artifact

Check the produced PDF, ntuple, histogram or merged result before calling the
work done. Dry runs, exit codes, timestamps, cached figures and success
messages are insufficient evidence.

- Read the actual event count in the merged file, the number in the built
  table or the axis in the rendered figure.
- Verify job liveness from the current scheduler or process state. An output
  directory alone proves nothing about liveness.
- If a check fails, first check for stale caches, wrong files or the wrong
  build directory.
- Script the comparison when possible and keep the script and output visible.
  Commit the check only when the result must remain auditable, as for
  reprocessing or migration.

Use [render-review](../render-review/SKILL.md) to check built documents and
figures, and [Explain the number](../principle-explain-the-number/SKILL.md)
to interpret a verified number.
