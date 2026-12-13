---
name: plotting-integration
description: Adapt an existing scientific plotting or report pipeline to emit evidence for numerical, inventory and visual review. Use when bringing a custom renderer into the scientific-agents workflow or connecting analyb-compatible review manifests without replacing the plotting library.
---

# Plotting integration

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/plotting-integration.md`, then `.agents/prefs/plotting-integration.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Read [plot evidence](references/plot-evidence.md). Find the plotting entry
point, scientific definition owners, save and composition path, and imported
library revision. Keep the project's library and conventions.

1. Inventory existing figure checks, numerical evidence, figure and page
   inventories, and provenance. Name the gaps before proposing adapters.
2. Record quantities, units, bin edges, normalization, ratios and
   uncertainties. Preserve them across API changes.
3. Emit evidence where the pipeline saves figures, typesets numbers and places
   panels. Derive inventories from the composition loop. Bind each record to
   the exact artifact and inputs.
4. Use supported analyb formats or equivalent explicit evidence. Keep missing
   checks open even when a renderer cannot emit a manifest.
5. Test one small working case and deliberate cases of missing, changed and
   stale evidence. Compare rendered numbers with an independent calculation.
6. Report changed entry points, evidence, checks and remaining reading tasks.
   Assess readability on actual final pages. Geometry checks and contact sheets
   cover different tasks.

Keep reusable renderer capabilities in their library and scientific formulas
with their analysis owner. An analyb fork is optional. For reader tasks,
encodings, composition and display conventions, follow
[scientific-plotting](../scientific-plotting/SKILL.md).
