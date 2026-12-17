# Long-Running Job Monitoring

Use this workflow when remote jobs outlive one interactive work step, especially
when terminal outputs feed a human-facing report or completion notification.
Monitoring is one phase of the parent objective, not the objective itself.
The preferred continuation path is one parent-owned wait: the `monitor_wait`
tool in OpenCode, or one background `scripts/monitor_wait.py wait` task in
Claude Code. Polling runs in local programs and consumes no model calls or
delegated-agent tokens.

Script paths below are relative to this skill. `AGENT_SESSIONS_DIR` (default
`sessions`, relative to the project root) names the folder that holds one
subfolder per session; a wait contract must live directly in one of them.

## Client scope

The evidence, authorization, terminal-validation, and recovery contract applies
across clients. The wait backend, `monitor_wait.py wait`, takes an owner
`--harness {opencode,claude,codex}`, `--session-id`, and `--owner-pid`;
`--message-id` is required only for `opencode`. The harness is recorded in
`registration.json`.

- OpenCode: the `monitor_wait` tool supplies the identities. The plugin that
  provides it is `scripts/opencode-monitor-wait.ts`; register it as described in
  [OpenCode](https://github.com/jtavizon98/scientific-agents/blob/main/docs/clients/opencode.md#registering-monitor_wait). Until
  the tool shows up in the agent's tool list, it is unavailable. OpenCode
  permission settings below describe this integration.
- Claude Code (environment and background re-invocation verified; no live job
  wait yet): every Bash shell has `CLAUDE_CODE_SESSION_ID`
  and `CLAUDE_PID`. Run one command with `run_in_background`; Claude re-invokes
  the session when it exits, with no model polling:
  `python scripts/monitor_wait.py wait --harness claude --contract <path> --session-id "$CLAUDE_CODE_SESSION_ID" --owner-pid "$CLAUDE_PID" --timeout-seconds <N>`.
  Keep `<N>` at or below 21600 ([wait length](#wait-length-in-claude-code)). A
  `wait_timeout` result with monitors still active is a re-arm trigger, not a
  terminal failure: rerun with a fresh `--event-id` (a completed event returns its
  stored result). The notifier treats `CLAUDE_PID` as the liveness signal, so a
  closed Claude process orphans the wait for recovery.
- Codex: unverified. Remote control of a session does not verify unattended
  continuation. Do not invent identities; record the gap and use manual
  recovery of existing evidence.

Do not claim a durable callback exists for an unverified client.

## Wait length in Claude Code

Observed in Claude Code 2.1.348: background tasks ran past 7200 s. In December
2026 a production ran 175 background waits there; 47 of them lasted more than
7200 s, the longest 20,407 s. A live wait ran about 9,400 s on 16 December and
re-invoked the session when it exited. This describes that version, not a
guarantee: a harness can change its limit. Pass `--timeout-seconds` up to 21600
(six hours), and use a lower value where a harness is known to end background
commands sooner. Keep the rule to re-arm on `wait_timeout`.

## Slurm resource sizing and pending-job adjustments

Before every substantial submission, retrieve comparable prior session evidence
and scheduler accounting; do not copy an old allocation without checking usage.
Record requested CPUs, memory, walltime and array concurrency alongside
Submit/Eligible/Start/End, Elapsed, TotalCPU, MaxRSS and exit state. Distinguish
queue delay from dependencies or array concurrency limits, and failed startup
from successful processing. Use task-step accounting when MaxRSS is absent on
the parent job. Explain workload differences before transferring a resource profile.

Choose the smallest request supported by measurements with explicit memory and
time margin. Keep application threads aligned with allocated CPUs. Include all
sequential processing passes in walltime; their memory peaks do not add. Small
smoke tests do not establish full-input peak memory. Consult the project's own
documentation for application-specific configuration and execution commands.

Before moving a large job to another host, inspect exact input replicas,
cache locations, SSH gateway routing and destination capacity. Measure a bounded
representative transfer and include staging time in the host comparison; do not
infer throughput from NIC link speed or label one sample as a bandwidth cap.
Compare alternative authenticated routes without changing shared control masters.
Additional streams need disjoint files and measured aggregate improvement; they
do not automatically increase bandwidth. Keep one command at a time per shared
master, and let the user establish any required interactive authentication.

When a queue delay threatens the iteration loop, proactively compare the ask
with measured use and current scheduler settings. Smaller requests can improve
placement/backfill; whether they improve priority depends on site configuration.
Treat `sbatch --test-only` forecasts as nonbinding, not evidence that replacement
jobs will start sooner. Do not repeatedly poll through model calls: use the
existing programmatic monitor after a bounded diagnostic.

Prefer a supported in-place adjustment of still-pending jobs over cancellation
when it achieves the same reduction. Check the installed `scontrol` documentation,
owner, exact array indices and current state immediately before mutation. Do not
assume pending-job edits also work on running jobs. For example, the command
`scontrol update JobId=<id> MinMemoryNode=8192` can reduce a pending array to
8 GiB per task on a site that permits it; this is an example, never a reusable
target ID.
Verify every index and ReqTRES after the command, preserving before/after evidence
and the original submission script. Record scheduler overrides separately.

Apply adjustments within the recorded task authorization; if cancellation or
replacement is outside that scope, present a concrete recommendation first.
Cancellation/resubmission must also account for monitors, dependencies and
continuations bound to the old job ID. Do not assume queue-age priority is lost:
inspect the site's age weight. An in-place resource change retaining the same
job ID ordinarily requires no monitor rebinding.

## Durable completion contract

Before submission or delegated monitoring, record in the owning `BRIEF.md` and
`STATE.md`:

- the parent session and owner;
- exact job identifiers, host, scheduler or service, and evidence locations;
- authorized job actions and actions that remain forbidden;
- polling interval, monitoring time limit, and handback condition;
- terminal validation required before results may be used;
- every downstream private report, review, delivery, and Git/source publication
  gate;
- separate blocker-escalation and completion-notification targets and methods
  when requested;
- one explicit completion sentence.

Before leaving a processing-to-artifact continuation unattended, verify the
actual merge/build CLI against the pinned software revision and exercise it on
small representative artifacts. Successful event-processing smoke tests do not
validate later commands. Keep stage-specific recovery so a merge or plotting
failure resumes from completed immutable outputs instead of repeating expensive
processing. Preserve separate failure and eventual completion notification evidence.

The completion sentence must describe the full user outcome. For example: the
session is not complete when jobs become terminal; it is complete only after
outputs are validated, the named report passes its required reviews, the
requested email is sent, and notification evidence is recorded.

When the final artifact is a substantial report for the user, internal completion
normally hands it to `awaiting human review`; it does not imply acceptance.
Keep machine-readable `session_status` as `in_progress` and the report release
held until the user accepts, supersedes, or closes it. Distinguish PDF delivery,
blocker escalation, completion notification, and Git/source publication even
when one authorized email performs more than one purpose.

Keep the same end-to-end items in the harness todo list. After compaction or
recovery, reconcile that list against the durable contract before continuing.
The database or UI history is useful diagnostic evidence but is not the
recovery authority.

## Permission and access preflight

OpenCode asks before a tool touches a local path outside the project directory;
see [OpenCode](https://github.com/jtavizon98/scientific-agents/blob/main/docs/clients/opencode.md) for permission semantics. Before leaving a
session unattended:

1. Record every required local read root and write root in the brief. Keep
   shared checkouts read-only and name the isolated writable worktree.
2. Confirm the project `external_directory` allowlist covers those roots and no
   broader parent. Unknown external paths must remain `ask`.
3. Use the build agent after plan approval. Do not expect a plan agent to gain
   edit access from an external-directory grant.
4. From the parent, perform one harmless read in each external root and a
   non-mutating writability check such as `test -w` in each required write root.
5. Name one approved local scratch directory in the task's access preflight
   (for example `/tmp/opencode/` on one OpenCode setup) and keep local
   temporary files there. Do not invent another temp root during unattended
   monitoring.

OpenCode V2 reloads configuration changes; verify the effective rules with a
fresh session before relying on changed permissions. If a service restart is
needed, let any active delegated call return or reach its bounded deadline,
checkpoint state and restart one parent at a time. Resume explicitly and
reconcile remote status; scheduler and grid jobs continue while the client is
stopped.

Do not use `--auto` for unattended work: it approves every request that
is not explicitly denied, not just the intended directories.

Use narrow allow rules for covered routine work; neither a rule nor a client
autoaccept setting enlarges the user's authorization. For an uncovered prompt,
return the exact path, operation and missing authority to the user (or the
agreed relay), then verify the intended worker resumed. A programmatic job
monitor does not answer permission prompts. Worker `idle/done` is not overall
closure. Apply the bounded-recovery policy in
[consequential actions](../../session-coordination/references/consequential-actions.md)
without manufacturing new approvals for already-covered technical corrections.

## Monitor selection

Preserve an existing authorized programmatic monitor and attach `monitor_wait`;
otherwise create the reviewed programmatic monitor described below. Delegate
polling only when the monitor scripts cannot run, and record that fallback in
`STATE.md`. Model delegation remains appropriate for bounded interpretation or
validation, not a file-waiting loop.

A delegated fallback is read-only and must name exact jobs, owner, endpoint,
deadline, terminal states, allowed validation and logs, forbidden job or source
actions, returned evidence, and handback condition. It does not transfer the
parent objective, report, interpretation, or notification authority. Run it
from the project checkout and follow [remote work](remote-work.md).

## Programmatic job monitors

Use `scripts/job_monitor.py` for durable polling of PanDA tasks, Slurm
arrays, and session dependencies. The monitor is read-only with respect to the
external system: it may query status and write local evidence, but it must not
submit, retry, cancel, delete, authenticate, renew credentials, inject a harness
prompt, or send mail.

Each monitor has a reviewed JSON specification in the owning session. Start
from the synthetic example for your backend:
[PanDA](monitor-spec.panda.example.json),
[Slurm](monitor-spec.slurm.example.json) or
[session dependencies](monitor-spec.dependencies.example.json), and
replace every placeholder before probing. You supply the job identity (PanDA
`task_id` and submitting `owner`, or Slurm `job_id` and the `ssh_alias` that
reaches the cluster), the expected counts (PanDA `files`, `events`,
`max_attempt` and `payload_hard_ceiling`, or Slurm `array_indices`), the
project-relative marker paths for a dependency, and the `poll` timings, each
at least 30 seconds. `interval_seconds` is the time between queries.
`lease_seconds` (default 86400) is the watcher's total lifetime, not a freshness
window: when it runs out the watcher stops with `lease_expired` even while the
job is still running, so set it beyond the job's expected duration.
`snapshot_ttl_seconds` (default twice the interval, at least 120) is how long one
snapshot stays valid. Run `validate-spec` first; it checks these fields
offline.

A PanDA monitor reads the BigPanDA JSON API by default. Where that API asks
for a token, set `target.source` to `pandaclient` and `target.setup` to the
shell commands that make `from pandaclient import Client` work with the
user's existing proxy (for ATLAS: `setupATLAS` and `lsetup panda`). The
monitor runs its read-only queries in a child shell after that setup, so it
also works under the `systemd` unit. The setup only prepares the environment
and never creates or renews a credential. pandaclient gives no task event
totals: the snapshot records `events` as null and adds an attention, so check
output events after the task ends. The monitor writes runtime state under that session's ignored
`monitor/` directory:

- `latest.json`: atomic normalized snapshot with an expiry timestamp.
- `snapshots.jsonl`: append-only observation history.
- `result.json`: terminal result or terminal monitor failure.
- `monitor.lock`: exclusive process lock preventing duplicate pollers.

Run one probe before starting a watch:

```bash
python3 scripts/job_monitor.py validate-spec --spec SESSION/monitor-spec.json
python3 scripts/job_monitor.py probe --spec SESSION/monitor-spec.json
python3 scripts/job_monitor.py start --spec SESSION/monitor-spec.json
python3 scripts/job_monitor.py status --spec SESSION/monitor-spec.json
```

`start` uses a transient `systemd --user` unit named `agent-monitor-*` so the
poller survives harness and terminal exits. A valid snapshot is authoritative
only until its `expires_at` value. A missing or expired snapshot is `stale`, not a
successful or terminal external task. Recover with `start`; the append-only
history remains in place and the monitor resumes from a fresh observation.

Normalized outcomes include `active`, `ready`, `topology_stable`,
`terminal_clean`, `terminal_with_failures`, `failure_attention`,
`invariant_violation`, `transport_error`, and `lease_expired`. The `status`
command reports an absent or expired nonterminal snapshot as `stale`.
The PanDA adapter distinguishes build, payload, and merge jobs, treats merging
as active work, detects truncated job responses, and fails closed on owner,
scope, retry, or payload-count drift. The Slurm adapter merges `sacct` history
with live `squeue` state, records per-index exit evidence, and fails closed when
an expected terminal array index is absent. Dependency monitoring reads only
machine-readable handoff markers and records readiness. External monitor
processes never prompt or wake a harness; the separate parent-owned wait tool
returns their durable evidence.

### Parent wait contract

Create a reviewed wait contract from `wait-contract.template.json` in
the owning session. It binds the parent to exact monitor specifications, a
fail-fast policy, a finite wait, post-handback authority, the complete outcome,
and optional notification authorization. Paths are project-relative and their
content hashes are recorded when the wait registers.

The default `fail_fast_all` policy returns success only after every monitor is
`terminal_clean`, `ready`, or `topology_stable`. It immediately returns the
first failure, attention, invariant violation, stale or absent monitor,
transport exhaustion, spec drift, or lease expiry. This is a handback, not
permission to repair the external task.

The parent owns the end-to-end obligation and notification authorization. The
wait coordinator owns observation and same-turn handback. The detached notifier
performs only the exact authorized delivery operation. After client loss, the
explicitly selected recovery owner reconciles orphaned or uncertain delivery.

After validating and probing the monitor specs, call the `monitor_wait`
OpenCode tool once with the contract path (Claude Code: the
background command above). The wait:

1. Atomically registers the calling session, message, contract hash, and spec
   hashes before inspecting terminal files.
2. Adopts matching live units and starts only missing units through the normal
   monitor start path.
3. Starts a detached local notifier and blocks the current tool call while
   reading monitor files. No model call occurs during this wait.
4. Returns normalized evidence to the same parent turn and marks it
   `delivered_to_tool`.

Runtime state lives under the contract's owning session at
`monitor/waits/<event-id>/`:

- `registration.json`: immutable caller, contract, and monitor identity.
- `state.json`: observation and delivery state with a transition history.
- `result.json`: atomic fail-fast group handback.
- `notification.json`: held, claimed, sent, or failed notification evidence. A
  `notifying` delivery state with only a claimed record means the external
  outcome is uncertain.
- `unit.json`: detached notifier unit metadata.

Observation progresses from `registered` to `waiting` to `completed`. Delivery
progresses independently through `pending`, `delivered_to_tool`, `orphaned`,
`notifying`, `notified`, `notification_failed`, `notification_unknown`, and
`acknowledged` as applicable. The CLI command `notification-unknown` records the
`notification_unknown` state. Operations are idempotent and reject identity
drift.

### Client loss and notification

The detached notifier uses the registered owner process only as a liveness
signal. If that process exits or the tool is interrupted, it marks the wait
`orphaned`, continues reading the already detached monitors, and writes one
durable completion. It never invokes the client, sends a prompt, or starts a
model.

Email is disabled by default. An exact command array and destination must be
authorized in the wait contract. The notifier claims one wrapper attempt before
running the command and never retries an ambiguous claim. This prevents an
automatic duplicate command but cannot guarantee exactly-once external delivery
if the process dies across the side effect. A durable `notifying` state then
requires the operator to inspect the transport, mark `notification-unknown`,
and acknowledge it. If no notification is authorized, the durable orphaned
result remains queued for startup recovery.

Inspect or acknowledge a known event without running a model:

```bash
python3 scripts/monitor_wait.py status \
  --contract SESSION/wait-contract.json --event-id EVENT
python3 scripts/monitor_wait.py notification-unknown \
  --contract SESSION/wait-contract.json --event-id EVENT
python3 scripts/monitor_wait.py ack \
  --contract SESSION/wait-contract.json --event-id EVENT
```

Use `notification-unknown` only after confirming the notifier unit is no longer
active and reconciling the external transport. Acknowledgement records
consumption; it does not validate external outputs or complete the parent
objective.

A normal or recovered handback authorizes only read-only validation and the
downstream actions already recorded in the wait contract and owning session.
Resubmission, cancellation, changed notification, or expanded scope requires
a new explicit authorization and ownership checkpoint. Repairing or retrying a
local technical step already covered by the recorded authority follows the
bounded-recovery rule in
[consequential actions](../../session-coordination/references/consequential-actions.md);
retrying an external job is a resubmission. Recovery
must restore or explicitly reassign parent ownership before acknowledging the
event, then update `STATE.md` when the queue is consumed.

### Handoff marker

An owned session writes `HANDOFF.json` atomically at coherent checkpoints. The
marker uses schema version 1 and contains:

```json
{
  "schema_version": 1,
  "session": "sessions/YYYY-MM-DD-task",
  "session_status": "in_progress",
  "updated": "2026-08-20T00:00:00+00:00",
  "owner_session_id": "ses_...",
  "checkpoint": "short factual checkpoint",
  "next_safe_action": "bounded next action",
  "releases": {
    "report": {
      "status": "held",
      "reason": "not yet ready"
    }
  }
}
```

Valid `session_status` values are `in_progress`, `blocked`, `paused`,
`complete`, and `failed`. A release is ready only when its status is
`released`; absence, `held`, or malformed content remains pending. A dependency
spec may instead require a terminal session status. The Markdown `STATE.md`
remains the human-readable source; update the JSON marker at the same coherent
checkpoint, never as a speculative promise.

Map Markdown `in progress` and `awaiting human review` to `in_progress`; map
`blocked`, `paused`, `complete`, and `failed` directly. `not started` has no
handoff marker. During human review, keep the report release held.

### Migration rule

Do not stop an existing watcher until the replacement monitor has passed spec
validation, produced a valid probe snapshot for the same task, and been started
successfully. Preserve legacy evidence. Record the replacement unit, spec, last
legacy observation, and migration timestamp in `STATE.md`. Monitor migration
does not authorize any external job action.

## Waiting on many jobs

One wait can cover many jobs (a production of dozens of PanDA tasks) when the
wait is a small program with a persistent state store. Whichever way it is
built, it keeps these rules:

- **Events stay pending until acknowledged by ID.** The wait records a change
  as an event and returns it. The owner acknowledges the event after handling
  it. A wait started with events pending reports them at once, so a restart,
  a crash or a lost handback never drops one. A forgotten acknowledgement makes
  every later wait return immediately, which is the point: it is visible.
- **The baseline persists across waits.** The last good status of each job is
  stored, not held in memory, so the next wait compares against it. A poll that
  cannot read one job leaves that job's last good status in place.
- **One lock allows one wait per state store.** A second wait on the same store
  fails at once instead of competing for events.
- **Unreadable status is its own exit code.** When no job's status can be read
  (expired credentials, scheduler down), the wait exits with a code distinct from
  "events pending" and "time limit". The count of unreadable polls in a row is
  stored, so it survives re-arming. Otherwise an outage looks like a quiet
  production.
- **Saved snapshots replay into a store of their own.** To test or recover with
  saved status maps, replay them into a separate store, never the one a live wait
  feeds: an older snapshot would move the live baseline back and raise a stop
  that was already handled.

The baseline change and its events commit in one transaction, so an
acknowledgement from another process while a wait polls loses nothing. Keep the
store on a local disk if it is SQLite; locks on a network home may not work
between hosts.

The ATLAS instance is `panda_wait.py` with its `panda_replay.py` store, described
in [task status events](https://gitlab.cern.ch/jtavizon/atlas-agents/-/blob/main/skills/atlas-grid/references/panda-tasks.md)
(section "Task status events"). It maps the rules above to exit 0 (events
pending), 4 (time limit), 3 (no status readable for several polls in a row) and 1
(bad settings or another wait holds the lock). It is a separate wait from
`monitor_wait.py` and does not replace the durable completion contract above.

## Agent-free periodic rebuilds

A report, status page or inventory that should be refreshed on a schedule while
a long job runs needs no agent and no wait. Run a small script from a systemd
user timer (or cron). The script stays read-only toward the jobs and exits
non-zero when it did not produce the artifact.

The script:

- Takes a lock so two runs never overlap: `exec 9>"$LOCK"; flock -n 9 || { echo "another run is active; skipped"; exit 0; }`.
- Writes its output to a new file and checks it before replacing the old artifact.
- Exits non-zero, with one log line saying why, when an input is missing or the
  check fails (an expired credential, an unreachable service). Never exit 0 with
  a stale artifact.

A user service and timer (names are examples):

```ini
# ~/.config/systemd/user/NAME.service
[Unit]
Description=Rebuild ARTIFACT
ConditionHost=HOST
[Service]
Type=oneshot
ExecStart=/bin/bash /path/to/project/refresh.sh
StandardOutput=append:/path/to/logs/refresh.log
StandardError=append:/path/to/logs/refresh.log
TimeoutStartSec=1h

# ~/.config/systemd/user/NAME.timer
[Unit]
ConditionHost=HOST
[Timer]
OnCalendar=*-*-* 07,19:00:00 Europe/Berlin
Persistent=true
[Install]
WantedBy=timers.target
```

- **Missed runs.** `Persistent=true` runs a missed activation at the next start
  of the timer, for example after a reboot.
- **Runs while logged out.** A user timer fires with no login session only when
  lingering is on: check `loginctl show-user $USER -p Linger`. Turning it on may
  need an administrator, so record whether it was on.
- **Shared home directories.** When several machines mount the same home, each
  sees the same units and each would run them. Set `ConditionHost=` to the one
  machine that has the data and credentials the script needs. The lock does not
  help across hosts unless its file is on storage that all of them lock
  correctly.
- **Visible failure.** A non-zero exit marks the unit failed. Read it with
  `systemctl --user status NAME.service`, `systemctl --user list-timers` and the log
  file. A timer that never ran shows no failure, so also check the log time.
- **Stop.** `systemctl --user disable --now NAME.timer`. Record the stop
  command in the session's `STATE.md` and stop the timer when the job it
  follows is finished.
- **Scope.** The units only schedule the script. Authorization for a rebuild
  covers the rebuild, not submission, retry or cancellation of jobs.

## Replacing a script that is running

Bash reads a script incrementally while it runs it. Editing the file in place
under a running process (a wait wrapper, a timer's script) can make that process
read the middle of a different file, and an in-place edit broke a running wait
wrapper on 15 December 2026. Write the new version to a new file in the same
directory and rename it over the old one:

```bash
cp script.sh script.sh.new   # or write script.sh.new directly (cp -p fails on filesystems that cannot keep permissions)
# edit script.sh.new, then check it: bash -n script.sh.new
mv -f script.sh.new script.sh
```

The running process keeps the old file's contents, since rename replaces the
directory entry and leaves the open file alone. The next start uses the new one.
Do the same for a script a timer starts.

## Terminal handling

Treat scheduler completion as a trigger for validation, not proof that the
scientific or production result is usable.

- On success, verify the predeclared file, event, checksum, schema,
  normalization, provenance, and storage gates before downstream analysis.
- On failure, inspect only relevant status and logs, record the concrete cause,
  and stop. Monitoring authorization alone does not authorize a repair or
  resubmission.
- On partial or mixed completion, preserve successful evidence and identify the
  smallest explicit decision needed for the remaining work.
- Update the owning state and any canonical processing ledger at each terminal
  batch, failure, resubmission, or monitor handback.

## Compaction and recovery

After automatic compaction, interruption, or a new owner taking over:

1. Re-read the owning `BRIEF.md`, `STATE.md`, processing ledger, and report
   contract before querying jobs.
2. Compare their job identifiers and timestamps with current read-only status.
3. Reconstruct todos for monitoring, validation, analysis, report production,
   required reviews, PDF delivery, human review, notification, and final state
   publication.
4. Preserve prior failures and superseded job identifiers in the journal; do
   not silently replace them with the latest attempt.
5. Continue only when the current authorization still covers the next action.

Never mark a session complete merely because a delegated monitor returned,
jobs left the queue, a PDF compiled, or an email command exited successfully.
Use the full completion contract.

## Completion evidence

Before setting `Status: complete`, record:

- final job/task states and terminal validation results;
- final report source and consultation artifact paths;
- required numerical, physics, copy, build, and visual reviews;
- human-review status;
- delivery, blocker-escalation, and completion-notification status, destination,
  timestamp, and non-secret transport result;
- unresolved limitations and the exact publication state;
- the final `RESULT.md` outcome and any remaining human decision.

Do not record message bodies, credentials, tokens, or private mail
configuration. A destination, timestamp, attachment name, and successful local
transport result are sufficient notification evidence.
