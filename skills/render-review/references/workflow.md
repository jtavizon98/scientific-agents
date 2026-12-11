# Render gate and review

Mechanical checks on a rendered PDF before visual review. The gate finds
clipped or overlapping text, small type, unresolved figures, build errors,
missing printed values, misplaced panels and half-empty pages, so reviewer effort goes to the
reading tasks declared in the review request. A pass does not certify reading-task
success or reference fidelity, and the gate has no combined score.

## Command

Run it on every candidate PDF before dispatching visual review:

```bash
python3 <skill>/scripts/render_gate.py gate --session <session dir> \
  --pdf <pdf> --log <tex log> [--blg <blg>] [--values <manifest>] \
  [--pagemap <map> [--plan <plan>]] \
  [--required-text <regex> ...] [--required-text-skip-pages 1,3-4] \
  [--forbid-text <patterns.json> ...] [--status <status record.json>] \
  [--forbid-rotation] \
  [--previous-manifest <old packet/manifest.json> --reviewed <reviewed.json>] \
  --contract <applicability.json> \
  [--blank-exceptions <exceptions.json>] [--max-blank-band <fraction>] \
  [--min-section-figure-share <fraction>] [--section-share-exempt <title regex> ...] \
  [--section-share-severity flag|fail] \
  [--profile slides] [--approver <approval identity>] \
  --out <new dir>
```

It binds every input by SHA-256, including registered value-source files, and
rechecks the bindings after all checks. It writes `gate.json`, the lint report,
and the review packet (`page-NNN.png`, labelled contact sheets, `manifest.json`).
Numbers, inventory, status and diff reports are written only when their
corresponding inputs are supplied. `lint-pdf`, `packet`, `diff`, `numbers`,
`inventory` and `status` run the parts alone; `--help` documents each check. Figures named in the PDF must
resolve on disk. The `lint-pdf` command owns
`--no-figure-check`, which explicitly records skipped figure checks; `gate`
always checks source figures and does not accept that flag.

## Coverage and visual dispatch

`blocked` means an unwaived failure was detected. `ready_for_review` additionally
requires disposition of all optional checks: `build`, `bibliography`, `numbers`,
`inventory`, `plan`, `reuse`, `required_text`, `forbidden_text`, `status`. A
supplied input runs its check. Without one, the check is `not_assessed` unless
`--contract` explains why it is `not_applicable`, or supplies PDF-specific,
hash-bound equivalent `external` evidence. `coverage.not_assessed` in
`gate.json` lists the checks left without either, and the preflight error names
them. A contract written before a check existed lacks its entry and so leaves
coverage incomplete: add the entry. For `status`, an artifact set with no open,
settled or superseded item to guard declares it `not_applicable` with the
reason; a set that has one passes `--status`. A `--status` file that is missing
or unreadable is a `status-invalid` fail. Lint-only
runs remain useful diagnostics but do not authorize model dispatch. Gate exit
status reports detected failures; always use preflight for dispatch readiness.

Example contract for a prose-only first edition (adapt reasons, never copy them
onto a numerical plotbook):

```json
{"checks": {
  "bibliography": {"status": "not_applicable", "reason": "No bibliography in this memo"},
  "numbers": {"status": "not_applicable", "reason": "No reported numerical results"},
  "inventory": {"status": "not_applicable", "reason": "Prose-only memo, no figures"},
  "plan": {"status": "not_applicable", "reason": "No planned figure inventory"},
  "reuse": {"status": "not_applicable", "reason": "First edition; no prior acceptance"},
  "required_text": {"status": "not_applicable", "reason": "No required label for this memo"},
  "forbidden_text": {"status": "not_applicable", "reason": "No settled choice or replaced revision to guard"},
  "status": {"status": "not_applicable", "reason": "No open choice, settings map or superseded input"}
}}
```

Here `--log` supplies the build check. An external disposition needs `status:
"external"`, a specific `reason`, absolute `path`, that file's `sha256` and the
candidate's `pdf_sha256`. The owner must inspect that evidence and its scope;
hash validation is not semantic approval. Use this for existing custom-composer
inventory/navigation checks rather than inventing a second implementation or
declaring unsupported page maps irrelevant. A revised artifact with available
prior evidence must use `reuse` inputs or explain bound equivalent reuse evidence.

Before each visual dispatch:

```bash
python3 <skill>/scripts/render_gate.py review-preflight \
  --gate <gate.json> --request <visual-request.json> --json <preflight.json>
```

The reviewer's brief carries the reader's standing rules and allowances from the
skills' settings (for example, pages stay upright), so a reviewer does not
report a decided choice as a defect. The request binds `gate_sha256` and declares `model`, `effort` (or honest inherited
visibility), `cost_tier` (`economy` or `escalated`), `route_reason`, `pages`,
`reading_tasks`, and `stop_condition`. Each candidate page must be selected or
belong to a justified family with `pages`, selected `samples`, and `reason`.
The complete raster packet is coverage evidence, not an instruction to send all
images to a model. Example family: `{"pages":[1,2,3,4],"samples":[1,4],"reason":
"Same layout; samples cover longest labels and signed tails; full geometry passed"}`.

The preflight rechecks artifact/input/output hashes and packet pixels, rejects
incomplete coverage and unaccounted candidates, and requires `escalation_reason`
for expensive routes. Models matching `--escalated-models` (your own list of
expensive models) cannot be labelled economy. Selecting more than
12 pages additionally requires `scope_reason`, including near-exhaustive requests; this is
an escalation checkpoint, not a recommended batch size. Reasons must name an
actual unresolved problem, not final status or page-count change. Report selected
coverage honestly; sampling does not create an individual verdict for unseen pages.
Each family containing candidate pages must sample a candidate, not only an
unchanged carried page. Diff localization boxes are omitted after page-count
changes because positional pairing would compare unrelated content.

Preflight is an explicit executable check. It does not intercept arbitrary native
or shell model calls; callers are required to invoke it. Automatic model pricing,
semantic validation of reasons and provider quota enforcement are not implemented.

## Rules

- **Fix before waiving.** A blocking finding in files you own is yours to fix,
  not a choice to hand the user. Prefer a real fix over a waiver; escalate only
  physics, policy or other owners' files. Example: figures that reference the
  standard PDF fonts without embedding them can be rewritten with Ghostscript
  (`gs -dBATCH -dNOPAUSE -sDEVICE=pdfwrite -sOutputFile=out.pdf -c "<< /NeverEmbed [] >> setdistillerparams" -f in.pdf`)
  before inclusion, then checked with `pdffonts out.pdf`;
  `\pdfinclusioncopyfonts` cannot embed them.
- **Blocking.** A `fail` finding blocks dispatch to visual review until it is
  fixed or waived. A waiver is an entry in `<session>/waivers.json`
  (`id`, `check`, the finding's `fingerprint` from `gate.json`, `pdf_sha256`
  or `figure_sha256` of the checked version, `reason`, `approved_by`). A
  finding carrying `figure` requires that figure's `figure_sha256`; only
  composed-PDF findings accept `pdf_sha256`. It covers that one finding in
  that one version; a changed artifact or a fingerprint matching nothing leaves
  it unmatched. When `waivers.json` exists (even if empty or malformed), the
  gate requires an explicit `--approver` identity and otherwise stops before
  checks or output creation. It applies a waiver only when `approved_by`
  exactly matches that identity and `STATE.md` records approval on one line:
  `waiver <id>: <reason> (approved by <identity>, <YYYY-MM-DD>)`, with the same
  id and reason. Identities are nonempty single-line strings without surrounding
  whitespace, commas or parentheses. The gate records the selected identity and
  hashes the waiver and state evidence. Preflight rechecks the state hash when
  any waiver was applied; approval withdrawal requires a new gate run. This is
  an evidence record, not identity authentication or authorization to approve.
  The caller must select an authorized approver under the project's policy. Flags,
  including density (`panel-narrow` under 4 cm, `page-underused` under 50 %
  of the content frame inferred across the pages, or of the page inset by
  12 mm for documents under three pages), are advisory and go to the reviewer as pointers.
  `density.sections` gives each top-level outline section's figure share of
  the content area; `--min-section-figure-share` turns a share below it into
  `section-text-heavy`, advisory unless `--section-share-severity fail`. The
  untitled front matter and sections matching `--section-share-exempt` (for
  example the reference list) are exempt. The project sets the threshold and
  the severity; with a threshold, a PDF without an outline gives
  `section-share-unmeasured`. Figures are placed forms and images of at least
  1 cm a side, and diagrams marked as figures: a TikZ picture inside a
  `figure` float counts once wrapped in `/Figure <</Alt (drawn figure)>> BDC
  ... EMC` (the preamble hooks in the render gate's docstring, for pdfTeX and
  LuaLaTeX); pictures outside figure floats stay unmarked. Decks use the slide
hooks instead (presentations deck template), which mark pictures outside
floats too, except overlays. A drawing left in
  the page content is flagged `drawing-unmeasured` and counts as text, as do
  tables, rules and shaded cells. A figure at least 25 % covered by
  running-text lines (20 glyphs or more) is flagged `figure-text-heavy` and
  counts as text: a grid of sentence boxes is prose, whatever draws it. A page shared by two sections is split at
  the second section's heading.
- **Required and forbidden text.** Use `--required-text` when the project
  requires text on every figure page (for example a status label such as
  "ATLAS Internal"): a claim like "on every plot" needs this scan as evidence.
  Use `--forbid-text` for text that must no longer appear: when a choice is
  settled or a revision is replaced, add a pattern for the stale wording (the
  choice still called open) and for the replaced revision's paths. The project
  or the decision record supplies the patterns; the skill ships none. The option
  repeats, so a project-wide term list runs beside a study's own. Patterns
  are Python regexes matched on whitespace-normalised page text, so a line
  break does not hide a match. Run `--forbid-text` on every artifact of the
  set, plotbook covers and how-to-read pages included. With `--pagemap`
  the figure pages are the mapped pages; without it every page is checked
  unless `--required-text-skip-pages` excludes it, and `gate.json` coverage
  records the scope. A waiver covers one finding like any other fail.
- **Status record.** When the artifacts restate the state of choices or inputs
  (open, settled, superseded) or carry a settings map or change list, pass the
  study's status record with `--status` on every artifact of the set. A line
  that names an item beside another status word than the record's, a page that
  names an item whose state is in `mark` or shows one of its `dependents` (the
  results computed from it, which may never name it) without showing that
  state, and a listed map that omits an item are fails; an item in a state with
  required fields (an open item's affected quantities, source and measured
  effect) that lacks them makes the record invalid. The format is in the
  script's `--help`; what the record holds is in
  [report production](../../report-writing/references/report-production.md#status-from-one-record).
  Fix the record or the producer that wrote the page, not the gate input.
- **Rotation.** `--forbid-rotation` fails every page stored with a rotation
  flag (`page-rotated`), as `pdflscape` writes. Use it when the reader wants
  every page upright and turns the view in the PDF reader; wide content is then
  typeset turned on an upright page (`lscape`). It is off by default.
- **Whitespace.** The default layout policy rejects large empty bands.
  Each page is rasterized in grey at 36 dpi; the tallest run of
  ink-free rows across the density frame, as a fraction of the page height, is
  `density.pages[].blank_band`. Above 0.25 it is a `page-blank-band` fail. The
  final page is measured but not checked. Fix the page first: recompose, regroup or
  enlarge. Where a band is necessary (for example a book-class title page or
  chapter end), record the exception in `<session>/blank-exceptions.json`
  (`[{raster_sha256, page, reason}]`, the hash copied from the finding; `page`
  names the page) and pass it with `--blank-exceptions`. The finding then
  becomes `info` with the reason. The exception lapses when that page's raster
  changes, a new page number included; one matching no page is flagged. After
  a re-render that leaves the excepted pages the same pages, refresh the hashes
  with `render_gate.py blank-exceptions <gate.json or lint.json> <exceptions.json>`
  instead of copying them by hand: it rewrites them only when the report's
  blank bands sit on exactly the excepted pages, and refuses otherwise, because
  a new sparse page needs its own reason.
  Blank-band exceptions do not use the waiver approval mechanism, but each one is listed in `gate.json`
  and the session folder, and visual review sees the page. Change
  `--max-blank-band` only for a reason recorded in `STATE.md`. The advisory `page-underused` flag counts
  placed figure boxes as used and misses blank space inside or below them.
- **Slides.** `--profile slides` is for Beamer decks and posters. Blank-band
  and density checks do not run. Pages sharing a PDF page label are one
  frame (Beamer's overlays); on all but a frame's last page, text wholly
  outside the page is hidden overlay text, skipped and counted as
  `overlay-hidden`, while text crossing an edge still fails. Font findings
  inside a placed figure carry `in_figure`: they fail on a main frame and are
  flags on a backup frame (`--backup-from PAGE`, the first backup page); text
  on the slide keeps the fail floor everywhere. `frame-words` fails a main
  frame that sets more than `--max-frame-words` words on the slide (default
  120; text inside a placed figure is not counted). `--dense-frames PAGES`
  excepts listed main frames from both checks; the deck's storyline gives the
  reason for each. Without `--backup-from` every frame is a main frame. A PDF
  without flat page labels is checked page by page.
- **Fonts.** Text under 5 pt at final placement fails; under 7 pt is flagged.
  Comparisons allow 0.05 pt tolerance for TeX-to-PDF point conversion. Short
  classified sub/superscripts fail under 3.5 pt, flag between 3.5 and 5 pt,
  and skip the 7 pt advisory tier. A script exemption requires known ownership
  by the same text object as its base. Type 3 glyph visibility requires
  nonzero-alpha painting inside that glyph's procedure; unrelated page paths
  and invisible render-mode text do not establish visibility.
- **Carry-over.** A page keeps an earlier verdict only when its raster at the
  same DPI is identical to a page listed in `reviewed.json`
  (`[{raster_sha256, verdict_ref}]`). Match identical rasters across page movement
  and count changes. Changed pages and neighbours are review candidates, not a
  mandatory exhaustive model assignment. Contact sheets cover the whole book.
  Verify page order, numbering and routes separately, including deletion or
  movement of unchanged pages. Footer changes do not carry automatically: use
  bound composition/body-placement evidence and a bounded family recheck, without
  silently masking pixels or claiming exact full-page identity. Final status
  does not reopen accepted appearance evidence.
- **Printed values and inventory.** `--values` checks each number recorded by
  `analyb.printed` against the PDF text; `--pagemap` checks each page's
  figures, headings and captions against
  `write_compact_plotbook(page_map=True)`. Maps must number pages exactly
  `1..page_count` in order and use the producer's consecutive two-column
  row/column slots. Inventory checks physical placement and exact heading
  and caption text in their intended regions, excluding figure-internal
  text; each caption must belong to its own figure. Value pages must be
   positive integers or null, and non-null source references must be registered.
   The gate pins analyb's schema and matching rule v4: unary signs, decimal
   digits, grouping, exponents and supported suffixes are checked as complete
   tokens. Unsupported or ambiguous numeric candidates fail closed. Context
   identifies the extracted row; column assignment and arithmetic are not
   checked. Blank value text and invalid context labels produce blocking
   `values-invalid` findings rather than aborting report generation.

For documents of three or more pages, the inferred density frame can hide
uniformly sparse content: identical small panels on every page can fill that
inferred frame and escape `page-underused`. Detecting that case requires an
independently declared frame. This advisory limitation does not affect the
12 mm inset fallback for shorter documents.

## Producer side

analyb's `check_figure` and `set_figure_check("warn" | "raise")` lint each
figure at save time and write a `<stem>.figcheck.json` sidecar that the gate
imports; `analyb.palette` reports colour distances under simulated colour
vision as diagnostics. The tool does not import analyb; compatible producers
can emit the same schemas (`analyb.figcheck` v1, `analyb.printed_values` v4,
`analyb.plotbook_page_map` v1). The exact value matching rule is pinned in
`scripts/render_gate.py` in this skill and checked against each manifest.

## Dependencies and policy tuning

This is the one dependency list for the checker; it does not import PyMuPDF.
Run it with Python 3.10 or newer and the Python package Pillow (install it in
your project's virtual environment). It also calls external executables that
come from your system package manager, not from pip: MuPDF's `mutool` 1.26 or
newer (including `mutool run`; Ubuntu 24.04 and Debian 13 ship older versions,
so install `mupdf` from conda-forge there) and Poppler's `pdffonts`, `pdftotext` and `pdftoppm`.
Building the PDF to check, and its logs, is your own document toolchain (for
example a LaTeX installation). The repository's synthetic tests additionally
use Matplotlib, pytest and `pdflatex` with `fontenc`, `lmodern`, `graphicx` and
`geometry`. No private artifacts or network services are needed.
Tests skip dependency-specific cases when their declared tools are absent;
inspect pytest's skip report rather than treating a partially skipped run as
full render validation.

Font size, blank-band size, panel width and page utilization are readability
policies, not proofs of scientific correctness. Defaults remain 5/7 pt for
blocking/advisory fonts, 0.25 for blank bands, 4 cm for panel width, and 50%
for utilization. `lint-pdf` exposes `--min-font-pt`, `--flag-font-pt` and
`--max-blank-band`; `gate` exposes the blank-band threshold and the profile,
and retains default font floors. A stricter floor, such as 18/24 pt for an A0
poster, runs as a separate `lint-pdf`. Panel/utilization thresholds are module constants, not CLI options.
Record reasons for policy changes and raster exceptions in session evidence.
Changing a stylistic threshold does not relax hash/schema validation, token
matching, figure resolution, clipping, overlap or inventory checks. Printed
value matching verifies transcription, not arithmetic, column assignment or
physics; visual review and domain review remain separate.

By default the gate runs lint (including source-figure checks) and a complete
raster packet. Optional checks without inputs are `not_assessed`, not passed
or silently skipped; only reasoned applicability or bound external evidence
completes their coverage. Without a previous reviewed manifest, every page is
a review candidate. `lint-pdf --no-figure-check` is an explicitly recorded
diagnostic skip, unavailable on `gate`. The final-page blank-band exemption
is automatic; it does not exempt that page from other checks or visual review.

## Verification

```bash
<python> -m pytest tests/test_render_gate.py -q -rs
```
