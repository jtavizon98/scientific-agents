---
name: source-library
description: Maintain shared BibTeX-format source records and claim-level citations across scientific reports. Use when adding sources, reconciling metadata, migrating bibliography entries, updating cited versions, or checking report citations and evidence identities.
---

# Source library

Before starting, read this skill's settings where they exist: the user's
`~/.config/agent-prefs/source-library.md`, then the project's `.agents/prefs/source-library.md`,
which wins on a conflict. Settings set values and add rules; they never relax
this skill's checks or approval gates.

Read [the owning workflow](references/workflow.md). Locate the user's
existing bibliography and citation conventions before making a new library.

Identify a source by its inspected edition, not just its title or URL. Reuse an
existing key when it names the same source; preserve specifically cited older
versions. Verify conflicting metadata against the source. Never invent a DOI,
author, date or pinpoint to make a bibliography complete.

Update the shared owning entry, then the affected citations. Keep passage
locators beside claims, including claims in captions and tables. Register local
evidence collections when they are independently citable, with member pinpoints
and a provenance manifest; do not register every intermediate file.

Check global key/shorthand uniqueness, cited-key resolution, metadata and
claim support separately. Build the affected reports with their actual backend
and inspect linked citations and bibliography backreferences. Report unavailable
sources or missing build tools as unverified, not passing. A local wording patch
does not require migrating an otherwise working older citation system.
