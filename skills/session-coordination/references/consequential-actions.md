# Consequential actions

Classify the operation before running it. User intent controls scope; recovery
checks do not create authorization.

| Level | Examples | Default handling |
| --- | --- | --- |
| Inspect | Status, logs, diffs, queue listing | Proceed read-only and scoped |
| Local reversible | Proposal edit, new branch, local test | Proceed within assigned boundary |
| Review inbox | Copy a ready artifact into the user's review inbox | Proceed and report |
| Git handoff | Commit and push the assigned changes | Apply the Git rules below |
| Shared/recoverable | Merge into another owner's repository, manual remote pull, external report delivery | Verify target and explicit intent |
| Operational | Submit or cancel jobs (including grid and Slurm), renew credential, mount/service change | Require explicit task authorization |
| Destructive/irreversible | Delete, overwrite, force-push, revoke | Verify recovery and obtain specific authorization |

## Git handoff

Without a standing rule, commit and push the task's own branch, then
report; push to `main` or another shared branch only on the user's
instruction. A project's recorded standing rule can cover pushing straight
to `main` without another question. Under such a rule, propose a branch
when the change needs review before landing, would break other sessions'
work, or is large enough to want a merge request. Respect narrower task
limits, branch ownership and repository approvals. Never infer publication
rights from plan confirmation, write access or passing checks.

Use [Git coordination](git-coordination.md#commit-and-hand-off) to verify
the destination and outgoing changes. Public pushes require both a clean leak
scan and public classification. If authority or evidence is missing, hold
the affected action and record what is missing. Merging into someone else's
repository requires specific intent. Force-push, including with lease, and
deletion remain destructive actions.

## Decide, record, report

Decide reversible details within the agreed goal and design. For open
[user decisions](../../grilling/SKILL.md), settle the question before
dependent work. For a choice the agent can make, follow these steps.

1. If a cheap run can settle it, run it and decide from the result
   ([prototype, don't ask](../../principle-prototype-dont-ask/SKILL.md)).
2. Otherwise choose the default best supported by the sources and the agreed
   contract, and record it in the session `STATE.md` under "Agent defaults
   (unreviewed)": the choice, the alternative, the reason, the evidence and how
   to reverse it.
3. Keep working. Mark every result that depends on an unreviewed default as
   awaiting human review, and list the open defaults first in the next report
   or handback.

Labels say who decided. Wherever a choice is labelled a decision (the user's,
the analysis's, "confirmed"), the label names the person and the record where
they made it. A choice an agent made stays an agent default until the user
accepts it in a record, however long it has survived. Never change the label or
the value of a user's decision without the user's record of the change. When
you carry a setting into a new round, check it against the record that decided
it, not against the previous round's label.

Keep confirmed decisions, agreed conventions and accepted results fixed.
If evidence calls one into question, reopen just that choice. Check action
authority separately.

## Acceptance

A push under standing authority does not establish human acceptance.
For workflow, tooling and skill work, a request from the user to push,
publish, merge or migrate the delivered work, made after seeing it, also
accepts it: record the user's words and the date under human review in
`RESULT.md` and close the session. A physics, statistical or numerical result
is accepted only by the user's explicit acceptance or superseded by a
successor; publishing it does not approve its conclusions.

## Preflight

Record the following before a public push, a push without standing authority, or a shared, operational or destructive action.

- observed host and identity;
- exact target and current state;
- intended change and smallest correct command;
- owner and authorization;
- blast radius and dependents;
- rollback/recovery path and verification.

Record authorization durably in the active `BRIEF.md` or `STATE.md`: who
authorized the action, the source instruction, exact scope and target, and when
it was given. A status such as `authorized` without that evidence is not enough
to recover or transfer authority to another session.

An exact recorded authorization remains valid for the bounded sequence it
names. Do not ask the user to reapprove each atomic command merely because a
generic default is more restrictive. Recheck or ask again when the target,
scope, state, consequence, recovery path, or user instruction changes.

## Attempt failure and bounded recovery

A failed command does not by itself use up the authorization for the task.
When the user authorized an objective or a bounded sequence, an ordinary
technical correction stays authorized as long as nothing material changes: the
same host, owners, sources and data, scientific behavior, files it may change,
resources, checks, claims and recovery path. Examples include a
local environment-bootstrap correction, a quoting fix, or resuming from
preserved immutable outputs. Preserve the failed attempt, use a new attempt
identity and distinct evidence paths, recheck current state, and review the
delta in proportion to risk before continuing.

A contract the agent wrote may make an attempt stop on failure, but it must
not turn the user's broader authority into a one-shot approval. A pinned hash
or exact command is a way to control evidence, not the authorization itself,
unless the user explicitly made that command or attempt count the limit. A corrected hash or new attempt can require independent technical
review without requiring the user to approve it again.

Ask again when recovery changes a material boundary: host or external system,
repository/ref or source semantics, scientific or numerical target, accepted
input or artifact, release/toolchain beyond routine bootstrap, mutation
namespace or destructive cleanup, resource/cost class, publication/delivery,
credentials, or the promised claims. A new remote submission or other
operational side effect also needs coverage from the recorded task
authorization. Do not use a minor recoverable failure to manufacture an
approval stop.

Distinguish Git/source publication from external distribution. Building an
ignored local PDF is local reversible work. Emailing it, uploading it, or
otherwise delivering it outside the workspace is a separate shared action whose
destination and artifact must be authorized. Blocker escalation and completion
notification are also separate purposes even when one email performs both.

Preview when the tool supports it. Re-check immediately before action if time
or external state could have changed. Stop on ambiguity, an unexpected dirty
tree, missing recovery, or a target mismatch.

Guidance is a default, not a way to reject explicit user direction. An
override must still name the actual scope and cannot waive platform safety or
access constraints.

## Cleanup authorization

A cleanup tool may remove items that are provably disposable without
per-item approval, for example clean, idle linked worktrees whose branch a live
`git ls-remote` confirms, provided the tool rechecks each target first. Every
other deletion in a cleanup report needs the user's approval of that exact
report (its hash or equivalent), recorded in the active `STATE.md` before the
approval flag runs. Approval of a workflow or general cleanup objective is not
approval of a report.

## SSH control-master safety

These invariants apply to inspect-level commands as well as consequential
actions, and belong in the root instructions so every session loads them before
remote work:

- One bounded SSH call at a time per control master.
- Never kill, replace or recreate the user's SSH master.
- On a failed `BatchMode` probe, ask the user for one interactive login, a
  [user-only step](../SKILL.md#user-only-steps). Never
  handle, request or copy passwords or passphrases, and never inspect SSH
  credential configuration.
- Submissions, cancellations and deletions need explicit intent.
- A failed network mount can hang filesystem calls. Inspect mounts read-only,
  never search them recursively, and never edit code through a mount.
