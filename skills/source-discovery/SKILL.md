---
name: source-discovery
description: Find and inspect sources for scientific claims, including bounded discovery or extraction through a logged-in browser or GUI session. Use when a report needs authoritative evidence, a protected source is unread, or findings must be handed to another session with citations.
---

# Source discovery

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/source-discovery.md`, then `.agents/prefs/source-discovery.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Start with the questions and claims. Reuse existing reading copies and
references. For a published method read the paper, for code behavior read the
implementation, and for what executed inspect runtime evidence.

1. Record bounded questions, known sources, desired editions and open
   conflicts. Record whether the search missed a source or verified its absence.
2. Inspect accessible originals. Record title, author or owner, stable URL or
   ID, edition or revision, source and retrieval dates, and access restrictions.
   Leave unknown metadata unknown.
3. Use supported browser or computer tools for sources in signed-in sessions,
   following their access rules. Sign-in or bot checks are
   [user-only steps](../session-coordination/SKILL.md#user-only-steps). Ask the
   user to complete the step there and read other sources meanwhile. Without a
   browser, hand off exact questions and links to the user or a GUI session.
   Keep credentials and session cookies in the signed-in session. Identify
   unread sources as unread.
4. Pinpoint findings by section, printed page, equation, table or code revision.
   Distinguish observations, interpretations and proposals. Verify OCR or
   extraction against the original where symbols or layout matter.
5. Return the [source handoff](references/source-handoff.md) with findings,
   metadata, conflicts, unread sources and next checks. Keep only needed
   excerpts and honor access and redistribution restrictions on copies.
6. Reconcile entries through [source-library](../source-library/SKILL.md).
   Receivers verify claim support and version before changing conclusions.

Treat secondary summaries, search results, agent memory and transcripts as
leads. Read the original before attributing findings to it. Scientific acceptance
requires its own review after delivery.
