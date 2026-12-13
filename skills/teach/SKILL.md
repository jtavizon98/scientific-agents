---
name: teach
description: Explain code, a method or a body of work so the user understands it, not only where it stands. Use for "teach me", "how does X work", "walk me through", code walkthroughs before changing something, or preparing to explain the work to someone else.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/bf0c7cd/pstack/skills/teach/SKILL.md
  also-source: https://github.com/cursor/plugins/blob/bf0c7cd/pstack/skills/how/SKILL.md
  adapted-for: scientific work
---

# Teach

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/teach.md`, then `.agents/prefs/teach.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Explain what it is, how it works and why it was built that way, at the user's
pace. Change nothing.

1. Pick a few things the user should understand, based on their purpose and
   what they already know. Put the depth where the question is.
2. Read the code, configuration or document. For a subsystem spanning many
   files, delegate two to four read-only slices and combine the findings.
   Check the actual release, configuration and logs.
3. Trace reasons as far as the question needs, using commits, merge requests,
   recommendations, papers or decision records. Follow
   [source-discovery](../source-discovery/SKILL.md), including its route for
   sources behind sign-in.
   Distinguish documented reasons from inference and state your confidence.
4. Define the thing plainly, using its common name. Show its role here
   (e.g. deciding which jets count as b-tagged), then the problem, mechanism
   and edge cases. Walk through one event, file or call when it helps.
5. Give the smallest complete answer in a sentence or two. Add depth as the
   user asks.
6. For three or more moving parts, build a short series of diagrams, adding one
   part each time. For a physics quantity, give the equation and define its
   terms before showing the implementation. Skip figures for simple points.
7. Keep it conversational. Skip quizzes, staged pauses and announcements about
   importance or difficulty. Stop at a natural pause. Without a live reader,
   end with the threads worth following.

For a saved code walkthrough, use the applicable sections from overview, key
concepts, how it works, where things live and gotchas.

Apply [unslop](../unslop/SKILL.md). Use one name per concept and describe the
mechanism directly.

**Reply** with the explanation itself.
