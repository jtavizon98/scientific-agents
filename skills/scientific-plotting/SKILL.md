---
name: scientific-plotting
description: Design, iterate and review scientific figures and plotbooks (distribution, ratio and diagnostic plots) against the scientific contract and the reader's final-page tasks. Use when creating or revising plots for a report, thesis or plotbook, including figures embedded in reports.
---

# Scientific plotting

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/scientific-plotting.md`, then `.agents/prefs/scientific-plotting.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Read [plot production](references/plot-production.md) for the workflow,
statistics and display conventions. Use [analyb](https://github.com/jtavizon98/analyb)
by default. Use [plotting-integration](../plotting-integration/SKILL.md) to
connect another library to the same evidence and review steps.

1. Recover the reader task, evidence, reference artifacts, imported library
   revision and owning recipe or API. Track coverage independently of page
   count. Record exact binning, normalization, ratios, uncertainties, reference
   acceptance features and reasons for departures.
2. Iterate on figures (question, encoding, render, reading test) and the
   plotbook (coverage, grouping, layout, reading test). Reopen either as needed.
   Try candidate layouts with scientific roles for rows and columns. Test at
   final size whether overlays save panels or page turns. Use color, line styles
   and markers when they help decoding. Keep study-specific grids, source
   splits and denominators local. See [design judgment examples](references/design-judgment.md).
3. Plot the equation as a function or its terms as histograms. Prefer standard
   forms, such as a HEP distribution with ratio, pull or diagnostic panels.
   Justify custom forms. Label shared x once and each y, symbols first unless a
   name like "second b-jet φ" reads more clearly. See "Design and iterate at two
   scales" in the procedure.
4. Make the plotbook readable on its own and prefer it first to avoid anchoring
   readers on the report. Keep long tables elsewhere. Include legends, colour
   keys, axes naming compared quantities and, where needed, a short reading
   note pointing to the report. Use one reading-guide page for repeat
   instructions. See "What a plotbook holds" for carryover to a second sample.
   Reuse [study assets](../report-writing/references/report-production.md#diagrams-as-asset-files)
   for shared diagrams and navigation strips highlighting the current step.
5. Use the library's plotting, labels, style, saving and composition. Name
   missing capabilities and extend the library with tests. Preserve scientific
   semantics, signed and zero content, variances, flows and required covariance.
   Aggregate whole source bins before display normalization. Use automatic
   binning only when explicitly selected.
6. Test uncertain and dense families with real data at final placement.
   Show numeric values by default in compact native cutflows and verify
   values and legibility, using adjacent tables if needed. Audit scales
   across the affected inventory. Keep one marker size throughout the document.
   Rebin or draw a line where crowded. Reserve label and legend space after
   overlays and transforms.
   Check glyphs, legends, data and errors for visibility at normal size.
7. Run the [render-review](../render-review/SKILL.md) gate with applicable
   values, inventory and coverage or bound equivalents. Mark missing checks
   not assessed and require a passing gate before visual dispatch. Recompose
   pages with a blank band over 25% of page height. Follow the
   [visual review protocol](../render-review/references/visual-review.md) and
   validate with `review-preflight`. For substantial plotbooks, use an
   economy image-capable independent reviewer. Supply the reader brief,
   reference rasters and residual reading tasks before the author's verdict.
   Confirm pixel access or mark not assessed. Require distinct
   reference-fidelity and reading-task findings. Use contact sheets for
   overview and selected final pages and justified family representatives
   for readability. Reuse accepted evidence, including unchanged moved pages.
   Final status or repagination alone leaves unchanged pages' evidence valid. Record
   exact artifact and page evidence and fix concrete findings. Validate
   numbers, inventory and navigation separately.
8. Iterate within the confirmed contract until reading tasks work and material
   defects are resolved. On presentation feedback, search the owning source
   and inventory for the same cause and inspect affected families before
   fixing the example. Follow bounded rechecks. Escalate scientific choices,
   conflicting preferences and genuine readability conflicts. Settle the
   plotbook before final companion prose and page routes, then verify and
   deliver the pair.

Recover existing agreements. Processing, scientific changes, uploads and
source publication require their own authorization.
