---
name: principle-fix-root-causes
description: Apply when debugging a failure or chasing a discrepancy between two results. Trace the symptom back to the first place something went wrong and fix it there.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/principle-fix-root-causes/SKILL.md
  adapted-for: scientific work
---

# Fix root causes

Find the first incorrect decision or unhandled valid state. A downstream
crash, empty bin or mismatched yield shows where the fault became visible.
Patching the symptom hides evidence and can undermine later comparisons.

- Reproduce the failure yourself on the smallest sample, run or event that
  shows it. Job submission and other gated actions keep their gates.
- Ask "why" at each stage until you identify the original decision in code or
  configuration. When stuck, instrument the actual values, configuration
  and error.
- Check whether the triggering state is valid. Handle a valid state where
  processing broke. Trace an invalid state to where it was created. Watch for
  clamping, swallowed errors, dropped events and silent defaults.
- If only reruns fail, inspect caches, intermediate files, locks and stale
  outputs selected by a glob.
- Fix every stage, sample or configuration with the same fault.
- If evidence was hard to find, propose an early signal such as a cutflow
  line, assertion or logged count.

If two fixes on the same assumption fail, stop and
[attack the premise](../principle-attack-the-premise/SKILL.md).
