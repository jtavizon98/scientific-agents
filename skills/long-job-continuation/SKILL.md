---
name: long-job-continuation
description: Wait for PanDA, Slurm or dependency jobs that outlive the current step without polling tokens or a polling subagent, using a durable monitor, one parent-owned wait and a recorded completion contract. Use when a job is submitted and the parent must resume on its terminal state.
---

# Long-job continuation

Read these files in order, skipping any that are absent:
`~/.config/agent-prefs/long-job-continuation.md`, then `.agents/prefs/long-job-continuation.md`.
Project settings take precedence. Neither file may weaken checks or approval gates.

Before registering a wait, read [long-running jobs](references/long-running-jobs.md).
For SSH, control masters and schedulers, read [remote work](references/remote-work.md).

`scripts/monitor_wait.py wait` waits on PanDA, Slurm or session dependency
specifications from `scripts/job_monitor.py`. Pass `--harness {opencode,claude,codex}`,
`--session-id` and `--owner-pid`. Only OpenCode requires `--message-id`.

- **OpenCode.** Use `monitor_wait` from `scripts/opencode-monitor-wait.ts`.
  [Register the plugin](https://github.com/jtavizon98/scientific-agents/blob/main/docs/clients/opencode.md#registering-monitor_wait)
  separately. Begin unattended work only when the tool appears in the list.
- **Claude Code.** Run one `run_in_background` command with `--harness claude
  --session-id "$CLAUDE_CODE_SESSION_ID" --owner-pid "$CLAUDE_PID"` and
  `--timeout-seconds` up to 21600 (observed for one version, see
  [wait length](references/long-running-jobs.md#wait-length-in-claude-code)).
  Exit wakes the session. On `wait_timeout` with active monitors, rearm with a
  fresh `--event-id`. See the exact command in
  [long-running jobs](references/long-running-jobs.md) and the
  [Claude Code guide](https://github.com/jtavizon98/scientific-agents/blob/main/docs/clients/claude-code.md).
- **Codex.** The callback is unverified. Keep the monitors and use an
  already-assigned capable OpenCode or Claude owner, or report the precise
  continuation gap. See the [Codex guide](https://github.com/jtavizon98/scientific-agents/blob/main/docs/clients/codex.md).

Use verified callbacks and real session identities. You can inspect retained
monitor evidence read-only. A new watcher assignment or integration needs
its own scope.

1. Record the full user-facing completion contract in the owning `BRIEF.md`
   and current authorization in `STATE.md`. See
   [session coordination](../session-coordination/SKILL.md).
2. Review a wait contract based on [the template](references/wait-contract.template.json).
   Use exact project-relative monitor-spec paths and start from the
   [examples](references/long-running-jobs.md#programmatic-job-monitors).
   Enable notification only for the exact destination and command the user authorized.
3. Validate and probe each specification. Do not replace live monitors just
   to use this tool.
4. Start one parent-owned wait through the client. Skip polling subagents and
   model-driven status checks while it runs. The sole exception is a recorded
   read-only fallback if the monitor scripts cannot run. See
   [monitor selection](references/long-running-jobs.md#monitor-selection).
5. Treat the return as a handback trigger. Validate external outputs and act
   only within the wait contract and the owning `BRIEF.md` and `STATE.md`.
6. When the client exits, the monitor stays detached. Recover by reading wait
   state and notification evidence, then explicitly restoring or reassigning
   ownership. Never start a model automatically.

The default, fail-fast-all, requires every monitor to finish cleanly or be
ready. The wait returns immediately on the first failure, attention,
invariant, stale snapshot, transport exhaustion, absent monitor or lease expiry.

For usage-limit continuation and executor waits, use [unblocker](../unblocker/SKILL.md).
