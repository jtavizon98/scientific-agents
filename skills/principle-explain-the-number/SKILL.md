---
name: principle-explain-the-number
description: Apply before you measure, and before you trust, report or act on a measured number such as a yield, an efficiency, a ratio or a timing.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/principle-explain-the-number/SKILL.md
  adapted-for: scientific work
---

# Explain the number

1. Before measuring, name the result that would change the decision and the
   noise floor. If statistical or run-to-run spread exceeds the effect, get
   more events or runs before continuing.
2. Ask why the result could not be twice as large or half as large. Identify
   the bound (acceptance, trigger, selection, weight, core, disk or queue) from
   a cutflow, profile or job counters. Trace it to the code.
3. Check what actually ran. Rule out wrong samples or periods, dropped or
   doubled weights, different normalization, binning or range, mixed units,
   cached or skipped stages, partial failures and effects too small to matter
   end to end.
4. Record the sample, weights, event count, spread and bound with the number in
   notes, a table or plot metadata.

For two processings of the same events, state why their ratio should be close
to one. If it differs, find the first stage where the results diverge before
interpreting the physics. That stage owns a discrepancy that persists
downstream.

Use [Prove it on the real artifact](../principle-prove-it-on-the-real-artifact/SKILL.md)
to verify the output itself, and [scientific-coding](../scientific-coding/SKILL.md)
for the code behind the measurement.
