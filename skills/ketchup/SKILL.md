---
name: ketchup
description: Catch the user up on what changed since their last message, in plain words, and list every call waiting on them so they can decide each from the reply alone. Use for /ketchup, when the user returns to unattended work, or when a relay or unblocker reports to the user.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/1ba91fc/pstack/skills/ketchup/SKILL.md
  adapted-for: scientific work
---

# Ketchup

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/ketchup.md`, then `.agents/prefs/ketchup.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Catch the user up from their own last message before the request. Assume they
saw none of the work after it, including notifications, delegate results and
relay traffic. Explain what changed and give them enough to decide each open call.

## Gather

Keep the catch-up read-only. You may send it through the agreed relay. Start
any code change, job, delivery or post as a separate step. Collect your work,
delegate reports and current state for every branch, job, artifact and agent
touched. Read `STATE.md` and its agent defaults. Verify each number against
its output and disclose corrections.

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
