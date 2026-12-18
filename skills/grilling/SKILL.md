---
name: grilling
description: Use on request or when the user must decide an unresolved question of purpose, scientific design or scope. Record choices already settled by dispatch.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/mattpocock/skills/blob/3744ea9/skills/productivity/grilling/SKILL.md
  adapted-for: research projects and consequential-work boundaries
---

# Grilling

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/grilling.md`, then `.agents/prefs/grilling.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Run this read-only pass on request or when the user must choose between
different goals, physics or analysis designs, or other material options
with no defensible default. For scoped work, apply settled choices and
proceed. Keep the checks required for the work.

## Establish the decision tree

1. Read relevant instructions, owning documentation, current state and
   implementation.
2. Investigate facts yourself or delegate bounded read-only exploration in a
   fresh context. Reserve questions for decisions the user owns. Run cheap
   probes that can settle a choice ([prototype, don't ask](../principle-prototype-dont-ask/SKILL.md)).
3. Map dependencies. Ask about a decision once its prerequisites are settled.
4. Apply conventions. For reversible choices within the agreed purpose and
   design, [decide, record, report](../session-coordination/references/consequential-actions.md#decide-record-report).
   Keep agent recommendations separate from user decisions.

## Work the frontier

Group independent questions about open user choices. Pause only the
affected work. Use a structured question tool when available. Give real
alternatives, lead with the recommendation and state its consequence. Over text relay,
number questions and make "yes" accept the recommendation. Allow free text
when the options are open-ended.

After each reply, reconcile contradictions, update dependencies and ask the
next set. Reopen settled choices only when evidence invalidates their premise.
If the user already specified all material decisions, go straight to the record.

## Confirm the decision record

Use the existing brief or state. A short reply suffices for routine work.
When the user's instruction settles material choices, quote it with its
date and source. Mark those choices "confirmed by dispatch" and proceed.
A delegate's summary, silence or your own recommendation cannot supply
confirmation.

Keep the record short and cover these points.

- decisions, scope and explicit non-goals;
- assumptions and supporting evidence;
- affected owners, repositories, interfaces or artifacts;
- implementation sequence, verification and acceptance criteria;
- rollout and recovery where applicable;
- unresolved blockers.

If choices remain open, ask the user to confirm or correct just those parts.
Record the reply and proceed when settled. Respect a request to wait for review.
Confirmation alone grants no permission and replaces no independent or domain
review. Check [action authority](../session-coordination/references/consequential-actions.md)
separately, even when the same message supplies it.

## Carry the contract into the artifact

Before implementation and at substantial handbacks, check the planned or
produced artifact against the agreed audience, use, references, prior contracts,
exclusions and concrete acceptance examples. Retrieve earlier standards before drafting
replacements. Resolve missing or conflicting requirements with the owner and
complete the agreed deliverable. This check adds no interview to routine work.
