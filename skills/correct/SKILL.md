---
name: correct
description: Use when the same mistakes keep recurring in a repository, to make the next agent unable to repeat them by changing structure, checks and tests before wording.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/1ba91fc/pstack/skills/correct/SKILL.md
  also-source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/no-prose/SKILL.md
  adapted-for: scientific work
---

# Correct

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/correct.md`, then `.agents/prefs/correct.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Assume agents see only the files they open, copy nearby examples and choose
the shortest working path. Make the right choice work from any entry point.

## Find the mistake classes

Read recent commits, reverts, review files, session records (`STATE.md`,
`RESULT.md`), instructions, workaround comments and any harness memory or
notes the user keeps. Group mistakes by class. Count a class once it has
happened twice.

## Fix each class at the highest level that works

1. **Structure.** Give each quantity one owner and each task one supported
   path. Keep one luminosity or normalization config, one function applying
   weights, or one source for a shared list. Delete obsolete scripts and dead
   paths.
2. **Checks.** Fail with an error that names the fix, including the file or
   function to use. Check weights, sample completeness or units in analysis
   code, or enforce the rule through a render gate, source check or lint
   rule. For widespread violations, fail only when a change adds one. Keep
   operational or safety prose until its replacement check exists and passes.
   Once the check fails on a real violation, delete the prose it replaces.
3. **Behavior tests.** Use synthetic inputs with a known answer. Fix or
   delete tests that miss broken behavior or fail on internal changes alone.
4. **Instructions.** Reserve prose for judgment calls. Skipping prose
   has no enforcement.

## Fix and prove

Start with the most frequent classes and use one commit per class. Prove
each new check fails on a real past mistake. Run the same command wherever
it is enforced. Put exceptions on the offending line with a reason and human
approval. Follow [workflow changes](../session-coordination/references/workflow-changes.md)
for changes to workflow and [grilling](../grilling/SKILL.md) for user decisions.

## Keep the rule table

In the project's agent instructions or a file they link, pair each rule with
its enforcer:

| Rule | Enforced by |
| --- | --- |
| Cutflow weights are applied from the first cut | assertion in the cutflow function |
| Built report passes the render gate before review | the render check |

When corrected, fix the mistake and add the rule. If the rule already
existed without enforcement, treat it as a repeat and fix it at the
highest level in the same change. Drop rules once their mistakes cannot recur.

**Reply** with each class, its evidence, the level used and why a higher one fell short.
