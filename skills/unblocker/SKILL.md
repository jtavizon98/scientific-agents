---
name: unblocker
description: Supervise named executors while the user is away. Use native stop hooks for routine continuation and question routing, or the Herdr supervisor for unattended waits, usage limits and recovery.
---

# Unblocker

Read the optional `~/.config/agent-prefs/unblocker.md` followed by
`.agents/prefs/unblocker.md`. Project settings win. Keep every approval gate.

Read the executor's `BRIEF.md` and `STATE.md`. Keep Queue, Running and Open
questions to the user current. The executor owns the work. The user decides
permissions and answers questions. Unless the brief explicitly allows another
round, stop an item before a second FIX round, a new design cycle or a method
comparison and ask one question. Never rephrase a blocked instruction to get
it through a classifier.

Choose one supervisor per executor.

- For Codex and Claude Code with a verified Stop hook, follow the
  [native setup](references/native.md). The [script](scripts/unblocker.py)
  can request one continuation when the executor explicitly reports ready,
  record stops and route questions. Start in observation mode.
- For OpenCode, unavailable hooks, usage resets, waits across turns or
  two-way relays, use the [Herdr procedure](references/manual.md).
  An agent assigned the unblocker role follows that procedure, including
  the wake test. A hook alone cannot wake a terminated client.

Do not claim coverage until you have observed the intended session respond.
Keep credentials, job control, approvals, publication and service recovery
outside the script. Dismiss supervision when the user requests it.
