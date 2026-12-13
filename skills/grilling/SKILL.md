---
name: grilling
description: Use when the user asks to grill or stress-test a plan, decision, or idea, or when project instructions require a pre-implementation decision pass. Inspects facts, resolves dependent decisions in rounds, and requires a confirmed decision record.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/mattpocock/skills/blob/3744ea9/skills/productivity/grilling/SKILL.md
  adapted-for: research projects and consequential-work boundaries
---

# Grilling

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/grilling.md`, then `.agents/prefs/grilling.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Run this read-only pass before implementation. Plan confirmation establishes
agreement. Consequential actions, including pushes, publication, remote
operations, deletion and credential changes, need their own authorization.

## Establish the decision tree

1. Read relevant instructions, owning documentation, current state and
   implementation.
2. Investigate facts yourself or delegate bounded read-only exploration in a
   fresh context. Reserve questions for decisions the user owns. Run cheap
   probes that can settle a choice ([prototype, don't ask](../principle-prototype-dont-ask/SKILL.md)).
3. Map dependencies. Ask about a decision once its prerequisites are settled.
4. Keep choices that materially affect scope, behavior, architecture,
   interfaces, risk, evidence, validation, rollout or recovery. Use project
   conventions for routine details. In ordinary work, handle scientific
   choices through [decide, record, report](../session-coordination/references/consequential-actions.md#decide-record-report).

## Work the frontier

Ask all currently answerable questions in one round, then wait. When the
harness has a structured question tool, use it. Give real alternatives,
lead with the recommendation and state its consequence. Over text relay,
number questions and make "yes" accept the recommendation. Allow free text
when the options are open-ended.

After each reply, reconcile contradictions, update dependencies and ask the
next set. Reopen settled choices only when evidence invalidates their premise.
If the user already specified all material decisions, go straight to the record.

## Confirm the decision record

Once decisions are settled, present one concise record with:

- decisions, scope and explicit non-goals;
- assumptions and supporting evidence;
- affected owners, repositories, interfaces or artifacts;
- implementation sequence, verification and acceptance criteria;
- rollout and recovery where applicable;
- unresolved blockers.

Ask the user to confirm or correct the record. Start implementation only
after confirmation. Reopen affected decisions on correction. Follow the
repository's authorization, independent review, source verification, physics
or numerical validation, and human domain approval requirements.

## Carry the contract into the artifact

Before implementation and at substantial handbacks, check the planned or
produced artifact against the agreed audience, use, references, prior contracts,
exclusions and concrete acceptance examples. Retrieve earlier standards before drafting
replacements. Resolve missing or conflicting requirements with the owner and
complete the agreed deliverable. This check adds no interview to routine work.
