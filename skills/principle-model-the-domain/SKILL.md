---
name: principle-model-the-domain
description: Apply when writing stateful logic, or when code branches a lot or repeats an assumption about the shape of the data across files.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/aaeb0ea/pstack/skills/principle-model-the-domain/SKILL.md
  adapted-for: scientific work
---

# Model the domain

Use data structures that prevent invalid states and remove repeated branches.
Choose the smallest structure that captures the rule:

- A type for values that belong together, such as a histogram that stores
  variances for its flow bins alongside other bins.
- An enum or union for exclusive modes, such as a `PlotMode` in place of
  separately validated flags.
- A result type with a validity mask for values that would otherwise use
  NaN or a sentinel.
- A map or registry for repeated name dispatch.
- A state machine for scattered flags and phase checks.

Reconsider when a change extends a branch chain, adds variables that must
stay in sync or repeats a shape or flag assumption across files. Keep plain
code when the logic is clear, local and unlikely to grow. An abstraction
should remove branches or invalid states.

Use [codebase-design](../codebase-design/SKILL.md) to place the module and its
seam, and [scientific-coding](../scientific-coding/SKILL.md) to assign each
convention one owner.
