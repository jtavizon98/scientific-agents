# Wait for a usage reset without another agent

Use one recovery route per executor. Confirm the brief permits automatic
continuation, reconcile active work and record the assignment in STATE.md.
Keep the client and host alive. An ordinary persistent terminal suffices.
Waiting uses no model calls. The resumed executor uses its own quota.
No route buys credits, switches accounts, answers dialogs or restarts services.

## Claude Code

For an interactive claude.ai session launch with a per-session override.

```sh
q=/path/to/unblocker/scripts/quota.py
python3 "$q" claude
```

The launcher passes `--settings '{"autoContinueAtUsageLimit":true}'` to Claude
without editing global settings. For a closed session add `--resume SESSION_ID`.
In an existing client check
**Continue automatically at usage limit** in `/config`. Check the client's
scheduled continuation notice when the limit hits. This relies on
[Claude Code's built-in wait](https://code.claude.com/docs/en/changelog).
It does not cover API billing errors or a terminated client.

## Codex

Run from the executor's working directory with Python 3.10+ and the same
local time zone and CODEX_HOME as Codex. Choose one command.

```sh
q=/path/to/unblocker/scripts/quota.py
python3 "$q" exec "Work through the assigned queue in BRIEF.md."
python3 "$q" watch HERDR_SESSION AGENT_NAME THREAD_UUID
python3 "$q" recover THREAD_UUID
```

The first command owns a new noninteractive `codex exec` run. It waits for
the process to exit before resuming the exact thread. Normal Codex exec
permission restrictions apply. The second runs alongside a **live local**
Codex terminal in Herdr. Get the exact name and native ID from
`herdr --session HERDR_SESSION agent list`. Leave the input empty and
the pane exclusively assigned. Start the watcher during work or while
already limited. Stop it with Ctrl+C before taking over the pane.

The third command waits on a **closed** local thread that already hit a
limit. Check that the old client is closed before using it. It resumes via
noninteractive Codex exec. Never use it to take over a live client.

The script checks the named thread in the local Codex state database and
the last record of that thread only. It accepts a terminal usage-limit
error with a recognized reset time. It waits through the displayed minute,
checks the same failed turn again and reserves one attempt per turn in
the user's local state directory. It never writes to the Codex database.
Successful completion, changed evidence, interruptions, dialog states,
unknown formats or an ambiguous submission stop recovery. Inspect before
restarting. A new quota failure on a new turn can schedule another wait.
No automatic restart after reboot. Verify progress in the executor.

The parser targets Codex CLI 0.179.0 and the Herdr 0.9.5 schema. Other layouts,
localized messages, remote clients and GUI sessions can require the
[manual fallback](manual.md). Use a separate route for questions.
