---
name: principle-build-the-lever
description: Apply to any non-trivial edit, migration, comparison or check. Build the script that does the work or proves it instead of doing or checking it by hand.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/principle-build-the-lever/SKILL.md
  adapted-for: scientific work
---

# Build the lever

Script any edit, migration, comparison or check beyond a couple of obvious
edits. Even a one-off warrants a script if it makes the result checkable.
Build the smallest tool a reviewer can read and rerun.

- Do the first unit by hand to learn the steps. Verify the script against that
  result and make it safe to rerun.
- Match the tool to the work. Use a script for edits across files, a generator
  for repetitive configuration, a query or table dump for comparisons, or a
  rerunnable check for verification.
- Prefer one script covering all units over delegates applying steps by hand.
  When delegates need the same recipe, write the steps, verification and
  write-scope limits once outside their write scope.
- For a result that outlives the session, commit the script beside it and name
  it in `RESULT.md`.

Verify what the script produced with
[prove it on the real artifact](../principle-prove-it-on-the-real-artifact/SKILL.md).
