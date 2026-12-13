---
name: principle-attack-the-premise
description: Apply when two or more fixes that share one assumption have failed the same check.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/principle-attack-the-premise/SKILL.md
  adapted-for: scientific work
---

# Attack the premise

When two or more fixes that share a premise fail the same check, write down
and test the premise before attempting another fix. Each failure weakens what
the fixes assumed.

1. State the common assumption in one sentence, for example "the inputs have
   the same event selection".
2. Script a rerunnable check whose result would differ if the assumption were
   false. Check where failures occur across samples, runs, bins or stages as
   well as their magnitude.
3. If the premise fails, look for a pattern it missed. If it holds, trace the
   fault further upstream. Earlier fixes may have treated a consequence.
4. Remove the condition that repeatedly puts a sample or bin on the losing
   side. A correction factor leaves the cause in place on every rerun.

This tests a fact the analysis assumes. If others depend on the premise as a
decision, settle it with [grilling](../grilling/SKILL.md). Use
[Explain the number](../principle-explain-the-number/SKILL.md) to check what the
failing number measured.
