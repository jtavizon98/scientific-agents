---
name: unslop
description: Cut AI tells from any writing while keeping scientific precision, calibrated uncertainty and the author's voice. Use on responses, progress updates, reports, documentation and commit messages.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/dc596cc/pstack/skills/unslop/SKILL.md
  adapted-for: scientific and engineering work
---

# Unslop

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/unslop.md`, then `.agents/prefs/unslop.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Scan for these patterns and rewrite. Preserve meaning, technical precision,
calibrated uncertainty, the intended tone and the author's voice.

## Patterns to detect and fix

Rule IDs are stable because other skills cite them. Leave gaps for removed
rules.

### Content

3. **Superficial -ing phrases.** Cut phrases such as "highlighting" and "ensuring", or substantiate them with real sources.
5. **Vague attributions.** Replace "Experts believe" or "Some critics argue" with a named source, or delete the claim.

### Language

7. **AI vocabulary.** Use plain words. Watch for additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore and vibrant.
8. **Fancy ways to say "is".** Replace "serves as", "stands as", "boasts" and "features" with "is" or "has".
9. **"Not just X, but Y."** State the point directly.
10. **Rule of three.** Use as many items as the ideas call for.
11. **Synonym cycling.** Pick one term and keep it. A protagonist needs no rotation through "main character", "central figure" and "hero".
12. **False ranges.** List topics directly when "from X to Y" has no meaningful scale.

### Style

13. **Em dash overuse.** Use periods or commas in place of em dashes. Avoid en dashes, hyphens and parentheses as substitutes.
14. **Colon overuse.** Use colons before lists and examples. Rewrite mid-sentence colon joins and drop comparison framing when it adds nothing.
15. **Boldface overuse.** Reserve bold for what needs emphasis.
16. **Inline-header lists.** Turn redundant labels like "**Performance:** Performance improved..." into prose. A bold lead-in ending with a period works when the rest adds information, as in "**Schema in TypeScript.** Tables live in one file."
17. **Title case headings.** Use sentence case.
18. **Decorative emojis.** Remove them from headings and bullets.
19. **Curly quotes.** Use straight quotes.

### Communication artifacts

20. **Chatbot phrases.** Cut "I hope this helps!", "Let me know if...", "Of course!", "Certainly!" and "Found the smoking gun!"
22. **Sycophantic tone.** Answer directly. Cut "Great question!" and "You're absolutely right!"

### Filler

23. **Filler phrases.** Use "to" for "in order to" and "because" for "due to the fact that". Cut "it is important to note that".
24. **Excessive hedging.** Reduce stacks such as "could potentially possibly be argued that it might" to "may".
25. **Generic conclusions.** Close with specific plans or facts when there are any.

### Jargon

26. **Abstract metaphor nouns.** Replace terms such as substrate (base), wedge or wedge in (add), vector (method), locus, vantage, nexus, primitive, harness, API surface, bedrock, scaffolding, modality, paradigm, gold-plating, ratchet, endgame, north star and flywheel with concrete words. Use the actual mechanism name for "ratchet" and "move out" for "evacuate" when moving code.

### Plain speech

27. **Say what it does, not how it feels.** Replace "SQL you can read" or "types that follow your schema" with facts such as "`.toSQL()` returns the exact string sent to the database" or "a column rename fails the build". Cut sentences that convey no concrete instruction, fact or number, including generic claims that fit any project unchanged.
28. **Shorten or split dense sentences.** Keep one idea per sentence. Cut clauses or split sentences that force rereading.
29. **Active voice.** Name the actor when known and relevant. Write "the loader parses the file" for "the file is parsed by the loader".
30. **Cut adverbs or strengthen the verb.** Give the measured time for "runs quickly" or the measured change for "significantly improves" when available.
31. **Prefer the plain word.** Write "use" for "utilize" or "leverage", "help" for "facilitate", "many" for "numerous" and "if" for "in the event that".
32. **Mannered prose.** Replace aphorisms, rhetorical fragments, personified code and stock framing with literal wording. Write "a parameter worth varying" for "a dial worth turning". Rule 26 covers metaphor nouns.
33. **Over-compression.** Use whole sentences with articles and verbs. Spell out arrows and unclear abbreviations. Write "The parser rejects a bad date, exits with code 2, and writes nothing" for "Parser rejects bad date → exit 2, no write".

## Scientific and technical writing

These rules take precedence over the patterns above.

- **Keep uncertainty from the evidence.** Name limitations such as a fit
  range, a small sample or an unvalidated mode. Rule 24 removes filler hedges.
- **Keep defined vocabulary.** Use terms such as harness, a surface in
  geometry or scale factor for their defined meaning, and use each consistently.
- **Keep notation exact.** Preserve mathematical notation, units, code,
  quotations, source titles and cited terminology. Parentheses are fine for
  units, symbols, citations and short asides. Rule 13 governs dashes.
- **Name the number.** Give the measurement, uncertainty and provenance in
  place of vague modifiers. Say when the number is unknown.
- **Label observations, inferences and proposals** when the distinction matters.
- **Use first person** for the author's own judgments or actions.
- **Follow the active formatting contract**, including journal, template or
  harness rules that override heading style or other rules here.

## Final check

Fix remaining machine-generated patterns. Cut the last sentence if it adds
nothing.
