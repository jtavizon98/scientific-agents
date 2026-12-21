# Native supervision

Use a private local directory outside version control and Python 3.10+.
Run from the executor's working directory. Pick a fresh database for each
assignment. Replace the sample paths and native session ID.

```sh
u=/path/to/unblocker/scripts/unblocker.py
db=/private/path/watch.db
python3 "$u" "$db" init codex SESSION_ID
python3 "$u" "$db" config
python3 "$u" "$db" status
```

Choose `claude` for Claude Code. Review the JSON printed by `config` and
merge its entries into [Codex hooks](https://developers.openai.com/codex/hooks/)
or [Claude Code settings](https://code.claude.com/docs/en/hooks). Preserve
other hooks and review trust in the client. The command prints configuration
without installing it. It includes Stop and PermissionRequest plus Interrupt
on Codex or StopFailure on Claude. The latter events suspend the assignment
without approving or denying a request. Verify the registration after reload.

Only the registered session and directory participate. Ask the executor to
end a turn with exactly `[[unblocker:ready:STEP]]` **only** after checking the brief,
unfinished queue, no live workers, shells, jobs, dialogs, review holds or open
questions. This is an explicit declaration. Codex cannot independently attest
to external job state. Claude must also report empty task and cron lists.
Replace STEP with a unique queue checkpoint such as `tests-passed`. Reuse
the same checkpoint until actual progress occurs. Each is consumed once,
including the observation. Any ordinary final message leaves the client stopped.
For one pending question
use a first line of `[[unblocker:question]]` followed by the exact call on
subsequent lines. Never include secrets. Return answers in the original client.

Check `status` for an observed ready event before running
`python3 "$u" "$db" arm` for a fresh turn. Arming expires after one hour and
covers distinct checkpoints until an ordinary stop or hold.
To deliver questions, pass `--relay /absolute/program` to `config`
only with explicit authority for that route. The trusted
executable reads one question on stdin. Exit zero means route acceptance only.
Check status after a failure or interruption and reconcile before retrying
manually. No automatic resend. The database stores questions locally.

The next eligible Stop returns a fixed continuation to the same client.
Verify a fresh tool call or write separately. An already continued turn,
unknown evidence or a held assignment never requests a continuation.
Run `python3 "$u" "$db" dismiss` to retire the assignment, then remove its
hook entries from your settings.
Use a fresh registration after a restart, change of identity or interruption.
For usage limits choose [quota recovery](quota.md) instead of this hook.
A missing hook event or outage needs the
[manual fallback](manual.md). Never run both supervisors together.
