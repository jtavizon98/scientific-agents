---
name: codebase-design
description: Shared vocabulary for designing deep modules in scientific code. Use when designing or restructuring a module's interface, when one rule (a tolerance, a formula, a binning or normalization convention) is implemented in several places, when deciding where a seam goes, or when code is hard to test through its public interface.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/mattpocock/skills/blob/abeeaf9/skills/engineering/codebase-design/SKILL.md
  adapted-for: scientific libraries and analysis code
---

# Codebase design

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/codebase-design.md`, then `.agents/prefs/codebase-design.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Design deep modules with small interfaces at clean seams. Test through those
interfaces. Scientific definitions stay with the owners named in
[scientific-coding](../scientific-coding/SKILL.md).

## Glossary

Use these terms exactly. Avoid synonyms such as "component", "service", "API"
or "boundary".

- **Module** has one interface and an implementation. It can be a function,
  class, file or package.
- **Interface** covers everything a caller must know, including the signature,
  invariants, ordering, errors, configuration, units and cost. A histogram
  ratio's requirement for matching bin edges belongs to its interface even
  when absent from the signature.
- **Implementation** is what the module does internally. Say **adapter** when
  discussing the seam.
- **Depth** measures how much behavior callers and tests can exercise for what
  they must know. A deep module has a small interface for substantial behavior.
  A shallow interface is nearly as complex as its implementation.
- **Seam** (Michael Feathers) is where a module's interface lives. Behavior can
  change there without editing at that location.
- **Adapter** satisfies an interface at a seam. Name it for its role, such as a
  file reader or an in-memory fake.
- **Leverage** is the benefit callers and tests get from reusing one
  implementation.
- **Locality** puts a rule, its fixes and their verification in one place.

## Deep and shallow, with an example

With `edges_match(a, b, tol)`, `safe_divide(n, d)` and
`propagate_error(n, d)`, each caller chains the helpers and picks a tolerance.
One `ratio(num, den) -> Ratio(value, error, valid)` can own grid
compatibility, zero denominators and error propagation. Look for entry points
to remove, parameters to simplify and decisions the module can own.

## Principles

- **Depth belongs to the interface.** Keep internal seams private to the
  module and its tests.
- **Apply the deletion test.** Imagine removing the module. If the complexity
  disappears, it was a pass-through. If it spreads to callers, the module
  earns its place.
- **Give each rule one implementation owner.**
  [Scientific-coding](../scientific-coding/SKILL.md) assigns ownership for
  formulae, selections, weights, normalization, binning and response
  conventions. Find or create that owner when copies diverge, such as edge
  tolerances, rebinning or reading squared weights.
- **Test through the interface callers use.** Reshape a module if tests must
  reach past that seam. See
  [test behavior, not implementation](../principle-test-behavior-not-implementation/SKILL.md).
- **Add a seam only where behavior varies.** One adapter leaves it hypothetical.
  Two establish it, typically production and a test stand-in.
- **Fail at the rule's owner.** Raise a clear error there to prevent callers
  from silently losing entries.

## Designing for testability

1. Accept dependencies from callers. A function that takes a reader or open
   file can use a temporary file in a test.
2. Return results directly. `rebinned = rebin(h, edges)` makes the result
   observable without checking hidden state after `h.rebin_inplace(edges)`.
3. Minimize entry points and parameters to simplify test setup.

## Relationships

A module's interface lives at a seam. Its adapters satisfy that interface, and
its depth gives callers leverage and maintainers locality.

## Rejected framings

- A ratio of implementation lines to interface lines rewards padding. Judge
  depth by the behavior the interface makes available.
- Language keywords and public methods cover only part of the interface.
  Include invariants and error modes.
- Use "seam" or "interface" in place of "boundary".

## Going deeper

- [Deepening a cluster](references/deepening.md) covers dependency categories,
  seams and replacing tests.
- [Design it twice](references/design-it-twice.md) compares parallel
  fresh-context designs on depth, locality and seam placement.
- [Architecture review](../architecture-review/SKILL.md) finds candidates
  across a codebase.
