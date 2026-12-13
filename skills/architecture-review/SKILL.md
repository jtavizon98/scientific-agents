---
name: architecture-review
description: Review a codebase for deepening opportunities: scope by hot spots or a named direction, map the failure record to modules, walk the code with a fresh-context agent, rank verified candidates, then grill the chosen ones. Invoke when the user asks for an architecture review.
disable-model-invocation: true
license: MIT; complete terms in LICENSE.txt
metadata:
  source: https://github.com/mattpocock/skills/blob/3744ea9/skills/engineering/improve-codebase-architecture/SKILL.md
  adapted-for: scientific libraries and analysis code
---

# Architecture review

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/architecture-review.md`, then `.agents/prefs/architecture-review.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Run a read-only review and finish with a decision record. Use the terms in
[codebase-design](../codebase-design/SKILL.md) exactly: module, interface,
depth, seam, adapter, leverage, locality, deletion test. Keep the project's
domain language and decisions from `AGENTS.md`, the owners named in
[scientific-coding](../scientific-coding/SKILL.md) and prior decision records.
Report a conflicting candidate only when the friction justifies reopening the
decision, and flag it for that reason.

## 1. Scope

- Follow a direction the user names, such as a module, subsystem or pain point.
- Otherwise prioritize files that change often. Use
  `git log --since=<date> --name-only --format= | sort | uniq -c | sort -rn | head -30`
  and `git log --oneline` for fix commits. Widen the date range if changes are
  scattered.

## 2. Mine the failure record

Before walking the code, table failures from fix commits and their messages,
session records and handoffs, reviews and council findings, issues, plots and
numerical results. Use columns for failure, source, module(s), class and who
found it. A bug found in external review rather than by a test points to a gap
at the interface.

Map failures to the modules that should own the broken rule. Mark inferred
mappings and use only observed history
([fix root causes](../principle-fix-root-causes/SKILL.md)). Prioritize recurring
classes such as diverging copies of a rule, silent loss, two sources of state
and conventions left to callers (units, flow bins, orientation).

## 3. Walk the code

Brief a fresh-context agent with the [codebase-design](../codebase-design/SKILL.md)
path, scope, failure table and project invariants. Ask for file:line evidence.
If no agent tool is available, clear your working notes and walk the code
yourself. Look for:

- One concept spread across small modules.
- Interfaces nearly as complex as their implementations.
- Pure functions extracted for testing while bugs remain at call sites.
- Duplicated rules. Run the copies on the same input.
- Coupling across seams, and gaps or difficulty testing through interfaces.

Apply the deletion test to each apparently shallow module.

## 4. Verify before reporting

Check every load-bearing claim. Open the cited lines, search for copies, run
implementations on the same input or time a suspected cost with a cheap probe.
Measure before asking which path matters
([prototype, don't ask](../principle-prototype-dont-ask/SKILL.md),
[explain the number](../principle-explain-the-number/SKILL.md)). Drop unverified
claims or report them with reduced confidence. Say what you could not verify.

## 5. Report candidates

Reply in the conversation. Use [report-writing](../report-writing/SKILL.md)
only if the user asks for a report or the list is long. Apply
[unslop](../unslop/SKILL.md) either way. Defer interface proposals. Rank
candidates by failure evidence and leverage. Give each candidate:

- **Files** with file:line.
- **Problem** tied to failures in step 2.
- **Deepening** in plain words.
- **Dependency category** from [deepening](../codebase-design/references/deepening.md).
- **Tests that move** and the interface-level tests that replace them.
- **Strength** as Strong (verified failures, clear owner), Worth exploring
  (partial evidence) or Speculative (a hunch).

List apparently shallow modules that pass the deletion test and modules already
deep in two short lists. Give the top recommendation and its reason, then ask
which candidates to take forward.

## 6. Grill the chosen candidates

Use [grilling](../grilling/SKILL.md) for the chosen candidates' constraints,
dependencies, module shape, what sits behind the seam, which tests survive and
which numbers must stay bit-identical. Use the project's decision record for
outcomes, including candidates rejected for load-bearing reasons. Compare
alternative interfaces with
[design it twice](../codebase-design/references/design-it-twice.md).

Confirmation settles the design. Follow the project's own process to authorize
implementation and replace tests as described in
[deepening](../codebase-design/references/deepening.md).
