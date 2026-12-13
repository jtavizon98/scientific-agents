---
name: scientific-mode
description: Entry point for non-trivial scientific work. Restates the goal, picks a playbook, copies its steps into the todo list and routes to the other skills as the steps need them. Use for /scientific-mode, or when the project's instructions make it the default.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/poteto-mode/SKILL.md
  adapted-for: scientific work
---

# Scientific mode

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/scientific-mode.md`, then `.agents/prefs/scientific-mode.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

## Start

1. Open with the goal in your own words, the question and the smallest
   useful deliverable. Proceed without waiting. If evidence rules out the
   request, show why and stop. Restate the goal in [the reply](#the-reply).
2. Start the todo list with the chosen playbook's steps verbatim. Keep
   skipped steps as `skip: <reason>`. If none fits, write and follow a
   short playbook in the session's `STATE.md`.
3. Before changing workflows, policy, analysis design, multiple repositories
   or a substantial report, get a confirmed [grilling](../grilling/SKILL.md)
   decision record. Routine local work needs none.
4. Proceed on reversible work and defensible scientific defaults. Record
   defaults, keep dependent results pending review and respect
   [approval gates](../session-coordination/references/consequential-actions.md).
5. Include the goal and this file's path in each delegate brief. Have the
   delegate read it. Resolve sibling links from this file.

## Playbooks

- [Study and comparison](playbooks/study-and-comparison.md) for studies,
  validation, reproduction or version comparisons.
- [Discrepancy hunt](playbooks/discrepancy-hunt.md) when results should agree.
- [Figures and reports](playbooks/figures-and-reports.md) for design,
  revision and feedback on figures, plotbooks and reports.
- [Talks and posters](playbooks/talks-and-posters.md) for presentations,
  recuts, group updates and posters.
- [Pickup, pause and cleanup](playbooks/pickup-pause-cleanup.md) to resume,
  pause or close a study.

Go straight to [long-job-continuation](../long-job-continuation/SKILL.md)
for long jobs and [unblocker](../unblocker/SKILL.md) for unattended work.

## Routing

| Task | Skill |
| --- | --- |
| Understand code, methods or results | [teach](../teach/SKILL.md) |
| Independently review scientific conclusions | [council](../council/SKILL.md) |
| Find and cite sources, including protected pages | [source-discovery](../source-discovery/SKILL.md), [source-library](../source-library/SKILL.md) |
| Write or rewrite scientific code | [scientific-coding](../scientific-coding/SKILL.md) |
| Design interfaces, place seams or consolidate rules | [codebase-design](../codebase-design/SKILL.md) |
| Review architecture on request | [architecture-review](../architecture-review/SKILL.md) |
| Make figures and plotbooks | [scientific-plotting](../scientific-plotting/SKILL.md), [plotting-integration](../plotting-integration/SKILL.md) |
| Write reports or check rendered PDFs | [report-writing](../report-writing/SKILL.md), [render-review](../render-review/SKILL.md) |
| Prepare slides, rehearsal packs or posters | [presentations](../presentations/SKILL.md) |
| Delegate, hand off, push, deliver or delete | [session-coordination](../session-coordination/SKILL.md) |
| Review leftover worktrees and builds, close a study | [workspace-lifecycle](../workspace-lifecycle/SKILL.md) |
| Edit prose, including replies | [unslop](../unslop/SKILL.md) |
| Capture a lesson | [reflect](../reflect/SKILL.md) |
| Address a repeated correction | [correct](../correct/SKILL.md) |

## Principles

Read each applicable principle in full. Name it and the choice it changed
in your reply.

- [Explain the number](../principle-explain-the-number/SKILL.md) before measuring, trusting, reporting or acting on a value.
- [Attack the premise](../principle-attack-the-premise/SKILL.md) after two fixes fail the same check.
- [Fix root causes](../principle-fix-root-causes/SKILL.md) when debugging or tracing discrepancies.
- [Build the lever](../principle-build-the-lever/SKILL.md) before non-trivial manual work or checks.
- [Prove it on the real artifact](../principle-prove-it-on-the-real-artifact/SKILL.md) before claiming completion.
- [Prototype, don't ask](../principle-prototype-dont-ask/SKILL.md) when a cheap run could answer a question.
- [Test behavior, not implementation](../principle-test-behavior-not-implementation/SKILL.md) when writing, changing or keeping tests.
- [Model the domain](../principle-model-the-domain/SKILL.md) when stateful logic branches heavily or repeats data assumptions.

## The reply

Open with the goal and what changed for the reader. If the user missed the
work, use [ketchup](../ketchup/SKILL.md) instead of the usual opening.
Give evidence or label each claim as measured, inferred or guessed in the
same sentence. State defaults and pending decisions with enough context to
decide. Run every check you can. Link only artifacts you read or produced
this session.
