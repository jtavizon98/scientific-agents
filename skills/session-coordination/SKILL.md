---
name: session-coordination
description: Coordinate work across agent sessions, GUI and terminal clients or machines with one writer per boundary and durable BRIEF/STATE/RESULT records. Use when delegating, handing off, resuming after an interruption, taking a consequential action, changing a workflow or policy, or running a GUI session beside a terminal one.
---

# Session coordination

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/session-coordination.md`, then `.agents/prefs/session-coordination.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Use the durable session templates in `references/templates/` and the
reference for your situation.

1. Before splitting work, name the owner, repository, branch, working
   directory, host and native session ID. Give each writer distinct files
   or a worktree and keep one integrator.
2. Brief delegates on the question, owned paths, evidence, constraints,
   expected outputs and stopping condition.
3. Keep `BRIEF.md`, `STATE.md` and `RESULT.md` for substantial, delegated or
   interruptible work. Routine local work needs no record. Fill the state
   header from the template, put renders and builds in the session's ignored
   `build/` folder, and list deliverables in `RESULT.md`. Unnamed build output
   in a closed session is offered for deletion.
4. At handoff, name the exact artifact and checks. Record creation, delivery,
   notification and human acceptance separately. List replaced sessions
   under `Supersedes` in the new `BRIEF.md`. For [acceptance](references/consequential-actions.md#acceptance),
   distinguish a user's request after review from a routine push.
5. Make reversible choices within the agreed design. Record defaults in
   `STATE.md` and leave dependent results awaiting review.
   See [decide, record, report](references/consequential-actions.md).
6. For commits and pushes, apply [Git handoff](references/consequential-actions.md#git-handoff)
   and the project's standing rules. Report the verified result.
7. After an interruption, check the records against Git status, processes and
   jobs. Resume a native session from only one client at a time.

## Which reference

- Splitting work across GUI, terminal or machines ([workflow](references/workflow.md)).
- Delegate brief and dispatch ([delegation](references/delegation.md)).
- Deleting, pushing, submitting, delivering, mounting or renewing
  ([consequential actions](references/consequential-actions.md)).
- Starting edits, updating a checkout, committing or handing code over
  ([Git coordination](references/git-coordination.md)).
- Changing policy, workflow, skills or enforcement ([workflow changes](references/workflow-changes.md)).
- Crash, disconnect or reboot ([recovery](references/recovery.md)).

For unattended work use [unblocker](../unblocker/SKILL.md). Herdr is optional.
See the [Herdr guide](https://github.com/jtavizon98/scientific-agents/blob/main/docs/clients/herdr.md).

## User-only steps

For CAPTCHA, passwords, passphrases, 2FA, interactive login or credential
renewal, leave the step to the user. Never perform, wait out or script it,
or ask for the secret. Immediately give the exact URL or command and where
to use it, such as the browser pane whose cookie you need or the named
terminal and host. Record the request and blocked work under "Blockers and
gaps" in `STATE.md` and, with an [unblocker](../unblocker/SKILL.md) relay,
under "Open questions to the user".

Continue independent work. If confirmation is still pending when that work
ends, end the turn with the request open. Resume the blocked step only on
confirmation. Delegates include the request in their handback.
