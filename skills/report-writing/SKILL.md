---
name: report-writing
description: Use when creating, extending, restructuring, or reviewing substantial reports, papers, technical notes, LaTeX sources, or PDF deliverables. Guides whole-artifact structure, evidence, copy review, build checks and visual review; does not install enforcement or reviewer tools.
---

# Report Writing

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/report-writing.md`, then `.agents/prefs/report-writing.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Build the report around the reader's question. Read the project's owning
writing workflow before editing and defer to it in a conflict. If none exists,
use this skill with [source-library](../source-library/SKILL.md) and
[render-review](../render-review/SKILL.md), and agree deliverables and checks in
the existing brief. Follow the [full procedure](references/report-production.md)
and use `scripts/check_report_sources.py`. Adapt the [template](references/template/README.md)
as needed. Use [scientific-plotting](../scientific-plotting/SKILL.md) for figures.
Keep the workflow portable.

Use an independent, read-only agent or human as `copy-reviewer`. Builds need
the project's toolchain, and visual review needs rendered pixels. Record and
hand back a capability gap with its gate still open. Installing the skill
grants no tools, permissions or automatic checks.

## Start with the whole artifact

Define the audience, question, use, status and authoritative evidence. Recover
the existing argument from source, contents, evidence and prior review. For
local revisions, reuse that orientation and open the affected source and pages.

For substantial explanatory reports, record in a project or session artifact
what subject matter, terms, mathematics and tools readers know, their preferred
sources, methods that need motivation, and which methods are standard or custom.
Link this record from the plan and active state. Introduce methods through
familiar sources. Explain and derive unfamiliar methods at the reader's level
and cite an additional authoritative source.

State the edit mode before writing. Patch a local issue when the organizing
model works. Revise structurally when the argument works but needs consolidation
or reordering. Rewrite when the organizing model misses the question. Fix
repetition, stale conclusions, chronology that obscures the argument and tables
with the wrong unit of comparison.

## Choose form by scope

Use the lightest form that fits the reader's task. Use a memo for one bounded
question, an article for one continuous study, and a book for several dependent
questions or substantial durable reference material. Use templates at that scale.

Outline content roles. Give current conclusions a home in the argument and move
exhaustive catalogues, provenance, chronology and superseded interpretations to
appendices or a journal. Separate source data from generated or repeated tables.

## Write and review

For a plotbook companion, follow the plotting workflow. Set coverage and a
provisional argument early, then settle comparisons and layout before final
prose and page routes. Reopen figure design when a comparison is missing and
recheck claims and navigation. Identify both final versions and the page map.
Keep the figure catalogue in the plotbook.

Write for a domain reader who missed the working sessions. Introduce populations
before ratios and methods before results. Use brief transitions or a worked
example when needed. Keep short companions concise by default. Give recurring
conventions and lookup material clear homes.
Choose page counts and layouts for this report. Distinguish observation,
inference, decision and proposal. Review the full draft for coherence and delete,
merge, move or rewrite where needed.

For substantial collaborator-facing reports:

1. Diagnose suspect existing structure with a copy review before editing.
2. Give the reader brief and complete draft to the read-only `copy-reviewer`
   before the author's verdict. Ask it to reconstruct the question, findings,
   comparisons and limits without session context. Invite structural changes
   and check each material claim against delivered evidence separately.
3. Resolve findings through the primary writing owner.
4. Validate sources, factual, numerical and domain claims separately.
5. Compile and inspect warnings. For external graphics, [check the figure
   files TeX opened](references/report-production.md#check-the-figure-files-tex-opened)
   before visual review.
6. Before visual delegation, run applicable build, geometry, printed-value,
   inventory and navigation checks over the complete artifact. Mark missing
   checks as not assessed and follow project preflight. Use an explicit economy
   image-capable route for residual reading tasks on new or changed layouts,
   family representatives and relevant flags. Supply reading-size rasters,
   useful contact sheets and detail crops. Keep PDFs out of the review request.
7. With a companion plotbook, include its text pages in copy and council
   review. Match status, numbers and sources across the pair.
8. Before delivery, have a strong reader who missed the reviews read the
   whole set blind, plotbook first. Fix or list its should-fix findings.
   See "Tiered review" in the reference.

Test reading tasks at final placement with selected pages at intended size.
Use contact sheets for organization and crops for ambiguous detail. Record
artifact, page, problem, reader impact and recheck. Mark unseen features as
not assessed. Check allegations against the artifact and distinguish defects
from preferences. Require direct artifact evidence for review findings.

Revise figures and document until material findings are resolved and reading
tasks work. Preserve coverage when splitting, consolidating or reordering.
Choose color, line style and markers for the context. Escalate decisions
outside the confirmed contract.

Reuse accepted evidence, including at final delivery. After repagination check
navigation and composition. After global styling changes recheck affected
families. Record sampling. Escalate model or scope only for a concrete open
problem. Optional suggestions leave an accepted review in place. Use source,
parsed text and copy review for structure and content. Use visual review for
rendered appearance.

Start needed reviews as soon as the draft builds. Wait for copy review before
sharing a substantial draft, even when asked for an early look, and give an
estimate meanwhile. Short internal notes may skip independent copy review
unless the brief requires it.

## Finish

Check the opening for question, scope, status and conclusion. Define terms
before use. Give each important claim one primary home and make tables and
figures answer the prose's comparisons. Keep current conclusions clear of
superseded ones. Match method explanations to the reader record and confirm
inspection of the rendered artifact through bounded rasters.
