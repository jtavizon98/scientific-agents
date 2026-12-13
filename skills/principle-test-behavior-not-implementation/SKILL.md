---
name: principle-test-behavior-not-implementation
description: Apply when you write, change or keep a test. Assert what the code's users can observe, so the test fails when that behavior breaks and keeps passing when only the internals change.
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/cursor/plugins/blob/aaeb0ea/pstack/skills/principle-test-behavior-not-implementation/SKILL.md
  adapted-for: scientific work
---

# Test behavior, not implementation

Test what users can observe through the interface: return values, errors,
readable state and written files. Keep a test if it fails when that behavior
breaks and passes when a refactor preserves it. Rewrite or delete tests that
miss wrong results or depend on private helpers, call order or intermediates.

- Drive the public interface with concrete input. Look for tolerances that miss
  wrong values and assertions that check only data built by the test.
- Get the expected result from a hand-worked example, published value,
  conservation law or independent implementation. Repeating the formula under
  test proves nothing
  ([Numerical evidence](../scientific-coding/references/implementation.md#numerical-evidence)).
- Prefer observable invariants. Rebinning preserves the sum of weights and
  the sum of squared weights. Filling twice in batches matches filling once. Dividing by a
  rescaled copy yields a constant in every bin with a nonzero denominator.
  Use random inputs to check a property without copying the algorithm.
- Exercise cases where failures could occur. A test for entry loss needs
  entries in flow bins.
- Assert the error type callers branch on. Leave message wording flexible.
- If review or a plot finds a bug tests missed, add a public-interface test
  that fails on the old code before accepting the fix.

See [codebase-design](../codebase-design/SKILL.md) for designing a testable
interface.
