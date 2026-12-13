---
name: council
description: Independent review by one strong model from each reachable provider, in parallel, with verdicts, an optional rubric score, a two-round limit and a recorded result. Use when the user says "council", and for the required independent review of a physics, statistical or numerical conclusion.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/t3dotgg/tstack/blob/1a1d7b0/skills/council/SKILL.md
  adapted-for: scientific work
---

# Council

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/council.md`, then `.agents/prefs/council.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

## Before the review

Fix known defects and run applicable tests, render gates and source checks
before sharing the updated work. Skip fixes to material the user wants to
discard in favor of alternatives.

## Members

Use the members and efforts in settings. By default, choose the strongest
model from each reachable provider at high reasoning effort or above and
record the choices. Use native subagents for the harness's models. For other
providers, prefer a native cross-harness tool and fall back to the configured
route. Use a fresh session even for the author's model family. Report
unreachable providers or named models and leave their seats empty.

## The brief

Give each reviewer the same question, artifact or diff, supporting evidence,
decisions outside the review and applicable skill settings. Omit your
conclusion about the work. Members work read-only and cannot see one
another's reviews.

Ask each member for:

- A verdict of accept, accept with changes, or reject.
- Findings backed by a run or calculation, or naming the exact missing assumption.
- Risks in a separate list.
- For a conclusion, the evidence that would change the verdict.

If grading during iteration, name the rubric and ask for scores alongside
verdicts. For reports and plotbooks use the
[review rubric](../report-writing/references/review-rubric.md). Ask for
scores only with a named rubric. A score leaves the verdict and findings intact.

For code, tell reviewers to accept evidence that narrow fixes, cosmetic
changes or rare cases work without requiring permanent tests. Ask them to
flag low-value or duplicate tests.

## Rounds

Run all members in parallel for each round. Check findings as they arrive
and plan fixes while others work. Leave files under active review untouched.
Wait for every member unless project settings mark one non-blocking. Treat
that member's late review as feedback and omit its verdict and score.

After blocking members answer, collect verdicts and summarize findings,
disagreements and next steps. Fix the findings you agree with and explain
rejections in the record. In a fresh round on the updated work, tell members
which earlier findings you fixed or rejected and why.

Stop at unanimous acceptance or after round two. Then:

- Fix supported findings or withdraw affected claims or mark them unsupported.
  Keep a rejected finding that a reviewer upholds in round two open unless a
  recorded run or calculation refutes it. Findings cannot become defaults.
- If evidence cannot settle a judgment call that changes a scientific claim,
  ask the user. For other judgment calls, take a default and record it under
  "Agent defaults (unreviewed)" in `STATE.md`. See
  [decide, record, report](../session-coordination/references/consequential-actions.md#decide-record-report).
- Follow the existing gates for consequential actions.

Put out-of-scope findings in leftovers. Once defects are fixed, skip tests
or helpers that only answer optional comments or raise a score.

## Record

Include this in `RESULT.md`, the report's review record if any, and your reply:

```markdown
## Council review

Question: <what was reviewed>
Rounds: 2
Missing: <provider not reachable, or none>

| Member | Round 1 | Round 2 |
| --- | --- | --- |
| <model, effort> | accept with changes | accept |
| <model, effort> | reject | accept with changes |
```

With a rubric, put its score after the verdict, for example
`accept with changes, 6.1/10, 0 blocking / 6 should-fix`. Add a scope score
only below its maximum. Compare scores across rounds for the same member
only. Write "no verdict" or "no score" for missing responses. Obtain any
human domain review the project requires.
