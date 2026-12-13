---
name: presentations
description: Plan, build and review talks and posters (Beamer slides, backup slides, a rehearsal pack, a PowerPoint copy) from a study, a thesis, a report or someone else's paper. Use for a defence, colloquium, seminar, journal club, group-meeting update or poster, and for re-cutting an existing deck for another audience or time slot.
---

# Presentations

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/presentations.md`, then `.agents/prefs/presentations.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

A talk is an argument the audience hears once. Show a rendered skeleton before
polishing, then help the presenter rehearse. Follow
[references/deck-production.md](references/deck-production.md), use the Beamer
and poster [templates](references/template/README.md), and export PowerPoint
with `scripts/export_pptx.py`.

## Storyline and skeleton

1. Read the brief and the source. For your own work, read the accepted report,
   `RESULT.md` and plotbook. For someone else's work, read the full paper. For
   a re-cut, read the existing deck. List reusable figures, diagrams, tables,
   colour keys and strips that highlight the current processing step.
2. Fill the [storyline contract](references/deck-production.md#the-storyline-contract):
   quote the brief, give each frame one claim as its title, fit the frame count
   to the slot, keep working terms off slides, and source every figure and number.
3. In the first session, render the [skeleton](references/deck-production.md#the-skeleton)
   with every main frame, claim and figure placeholder. Check the brief and get
   the presenter's confirmation on the rendered pages before polishing. Record
   agent defaults in the storyline.

## Build

- Copy `references/template/` into the deck's working folder. Set author,
  institute and `\addbibresource` per its README and keep the frame structure
  in deck-production. Give the presenter the source and build command with
  the first draft. Keep their edits verbatim. See
  [the presenter's source](references/deck-production.md#the-presenters-source).
- Use one idea per frame, a claim for the title and the audience's vocabulary.
  Set at most 120 words per main frame. Use `\pause` only when the argument
  needs it.
- Reuse plotbook or report figures with axes intact. For your study, use its
  diagrams, navigation strips and number macros. Generate each number from its
  owning artifact and keep claims within the written evidence. See
  [deck-production](references/deck-production.md#diagrams-and-navigation).
- Ask separately about structural changes after confirmation. Default to the
  agent's judgment for wording, naming and layout.

## Check, rehearse and deliver

- On every build run the presenter's request asserts and
  [render-review](../render-review/SKILL.md) with `--profile slides`. Fix
  blockers in their owning source.
- Review claims each time the source changes. Use independent visual review at
  the skeleton, the draft for the recipient named in the brief, and the final,
  per
  deck-production's Build and review step 4. Record interim drafts as
  author-checked only. Use copy review when others will judge the talk.
- With the first full draft, write the
  [rehearsal pack](references/deck-production.md#the-rehearsal-pack) with points
  per frame, terms to define, expected questions and coaching instructions.
  Time the rehearsal the day before and apply its findings to the deck.
- Export `.pptx` when listed in the storyline. Deliver as awaiting review to
  the user's review inbox if configured. The presenter publishes to the audience.
- Apply late requests directly on the day and write the closing record
  afterwards. See [the day of the talk](references/deck-production.md#the-day-of-the-talk).
