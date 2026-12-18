---
name: ketchup
description: Catch the user up on what changed since their last recorded review, in plain words, and list every call waiting on them so they can decide each from the reply alone. Use for /ketchup, when the user returns to unattended work, or when a relay or unblocker reports to the user.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/1ba91fc/pstack/skills/ketchup/SKILL.md
  also-source: https://github.com/t3dotgg/tstack/blob/b4260d8/skills/catch-up/SKILL.md
  adapted-for: scientific work
---

# Ketchup

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/ketchup.md`, then `.agents/prefs/ketchup.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Start with the latest acceptance or human review in `RESULT.md` or `STATE.md`
that shows what the user saw. Use it only for the work it covers. Treat the
last message as context. Pending review and delivery alone do not show what
the user read. For everything else start at `BRIEF.md`. If records are missing,
reconstruct the goal from available evidence and flag uncertain coverage.

## Gather

Keep catch-up read-only. Use an agreed relay only within its authorization.
Closing, commenting, rebasing, pushing, job changes and cleanup are separate
[actions](../session-coordination/references/consequential-actions.md).

Check the live remote and default branch, relevant open and closed PRs or
MRs, CI, reviews and jobs. Compare with local changes, artifacts, delegate
reports and the defaults in `STATE.md`. Treat chat as a lead. Verify numbers
against outputs and disclose corrections. Mark unavailable checks unknown.

Before recommending a restart, check whether the problem remains. Has the
work merged, become obsolete or been superseded? Is someone further along?
Compare changes on the target branch since divergence with the assumptions,
interfaces and paths the work uses. A clean rebase alone cannot show it fits.
Give the evidence for stopping, continuing or reworking it. If unsure, keep
the question open.

A **call** is a user-only step, such as an unsettled scientific choice,
approval, gated action or access you lack. Include all open calls, even old
ones, and every unreviewed agent default with its dependent results. State
the pick, evidence, risk and effect on the result or reader. Mark missing
facts "unknown". Keep agent-owned work out of the calls.

## Write

Open with one sentence naming what waits on the user, or saying nothing
does. Follow with the goal if needed. If nothing happened and nothing
waits, say so and stop.

Give one plain-spoken line per requested outcome and its status (done,
running, failed or unchecked). For a small update use under 100 words.
For example, “The yield gap was a missing trigger weight.” Name bugs found
and fixed. Leave user-dependent work pending. Translate internal
labels, such as stage names, study codes and branch names. Point to a plotbook
page when it shows the change.

Keep result numbers and say what each measures and whether it was measured,
inferred or guessed ([explain the number](../principle-explain-the-number/SKILL.md)).
Keep hashes, paths, commands and test counts in `RESULT.md` unless the user
needs them to act.

Put calls in descending risk order, around 30 words each:

- State the call, your pick and what changes in the result.
- Give the evidence and risk, even if low.
- Give the cost of waiting when it goes beyond delay.

For a shared call, give the pick once and list each affected item. Give each
option's gain and cost. End with one line on work you can do yourself. On a
phone relay, number calls and make "yes" accept your pick. Keep every call
complete even when it takes more words.

Write through [unslop](../unslop/SKILL.md).
