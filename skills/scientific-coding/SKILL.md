---
name: scientific-coding
description: Write, revise, or reconstruct scientific code with readable scientific stages, sourced reasons for meaningful changes, and numerical evidence. Use for scientific scripts, libraries, analysis configuration, and traceable rewrites; scale the record and validation to the task.
---

# Scientific coding

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/scientific-coding.md`, then `.agents/prefs/scientific-coding.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Make the scientific transformation and its rationale inspectable. Read the
repository instructions, scientific sources, implementation and workflow.
Follow native framework conventions, scope, and project decision and domain
review requirements. Reserve scientific approvals for the owning process.

## Choose the depth

- For a small change, explain why, cite evidence, run a focused check and update
  the existing rationale where behavior changes. Use existing records.
- For substantial work, read [Scientific implementation](references/implementation.md)
  before design or edits. Set the stage contract, keep a concise logical-change
  record in the repository and give a walkthrough. For small changes consult
  only the sections needed for validation, composition or performance.
- For explicit historical reconstruction, also read
  [Reconstruct a trace](references/reconstruction.md). Keep exact ancestry,
  patches and evidence sufficient to recover the requested lineage.

## Establish the scientific contract

Before substantial work, record the question, authoritative source, owning
repository and layer, inputs and outputs, stages, invariants, units and
boundaries, expected scale, validation oracle, acceptance evidence and
non-goals. Add a performance baseline and regression gate when relevant.
Reuse the project's decision record and resolve material scientific or
architectural choices there before implementing.

## Expose the procedure

Keep the top-level path in scientific order and name values and helpers by
physical or mathematical meaning. Give each formula, selection, weight,
normalization, binning and response convention one implementation owner.
Use independent oracles for diagnosis. Apply
[codebase-design](../codebase-design/SKILL.md) when a rule recurs across
modules or a module's interface is hard to test. Follow
[test behavior, not implementation](../principle-test-behavior-not-implementation/SKILL.md).

Split stages for distinct contracts, reuse or useful direct tests. Keep short
linear transformations together where clearer. Use native framework
configuration and thin domain adapters. Comment choices, sources, units,
conventions and measured performance constraints.

## Explain meaningful changes

For each logical change, link the diff or before/after implementation,
supporting source and check result. Give the reason, mark inference or new
decisions, state changed and invariant behavior, and name remaining gaps.
Identify exact sources and artifacts where needed. Keep unknown motives
unknown. Check definitions against scientific evidence and historical motives against
the record.

Keep lasting rationale with its owning code or configuration, and longer
decisions in repository documentation. For substantial work, reuse its
change or decision record or add a concise Markdown record in its documentation
area. Link each entry to the diff, source and result. Authorized commits can
supply evidence and remain optional. Keep commands, logs, attempts and handoffs
in session records and link shared evidence.

## Verify and hand back

Run focused checks for each change and full framework runs at
behavior-changing milestones. Use real artifacts and inspect numbers and
plots. Keep small independent cases for invariants and demonstrated bugs.
Revise expectations when a definition changes intentionally.

Compare upstream identities and accounting before accepting downstream
agreement. Preserve failures and limit claims to tested inputs, modes and
scale. For substantial work, walk through the entry point, stages, formula
owners, framework wiring, checks, extension points, performance and gaps.
Keep it in the repository unless a separate report was requested.
