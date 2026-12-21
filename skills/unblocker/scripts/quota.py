"""Wait for Claude Code or Codex usage resets without a model or a second agent."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import time
from uuid import UUID

PROMPT = ("Resume the interrupted queue per BRIEF.md after the usage reset. "
          "Check live work and recover interrupted workers from saved context. "
          "Respect existing stop conditions and pending user decisions.")


class Hold(Exception):
    """The operator must inspect before another attempt."""


def reset_time(message, completed):
    # Codex renders a local clock for today, or a full date for later days.
    match = re.fullmatch(
        r"You[’']ve hit your usage limit\. .*?try again at "
        r"(?:(\w{3}) (\d{1,2})(?:st|nd|rd|th)?, (\d{4}) )?"
        r"(\d{1,2}):(\d{2}) (AM|PM)\.", message)
    if not match:
        raise Hold("unrecognized reset time")
    month, day, year, hour, minute, meridiem = match.groups()
    date = datetime.fromtimestamp(completed).date()
    if month:
        months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
        date = date.replace(year=int(year), month=months.index(month)+1, day=int(day))
    if not 1 <= int(hour) <= 12:
        raise Hold("invalid reset hour")
    clock = datetime(date.year, date.month, date.day,
                     int(hour) % 12 + 12 * (meridiem == "PM"), int(minute))
    # Take the later occurrence on a fall-back night. Never guess a missing hour.
    stamp = max(clock.timestamp(), clock.replace(fold=1).timestamp())
    if datetime.fromtimestamp(stamp) != clock or stamp + 60 <= completed:
        raise Hold("ambiguous or past reset")
    return stamp + 60


def thread_path(thread):
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).resolve()
    uri = (home / "state_5.sqlite").as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as db:
        row = db.execute("SELECT rollout_path, cwd FROM threads WHERE id=? AND archived=0",
                         (thread,)).fetchone()
    if not row or Path(row[1]).resolve() != Path.cwd():
        raise Hold("missing thread or changed directory")
    path = Path(row[0]).resolve()
    if not path.is_relative_to(home / "sessions") or not path.name.endswith(f"-{thread}.jsonl"):
        raise Hold("unrecognized thread path")
    return path


def latest(path):
    # A partial append or an oversized final event is never authority to resume.
    with path.open("rb") as stream:
        stream.seek(max(0, os.fstat(stream.fileno()).st_size - 65536))
        tail = stream.read(65536)
    if not tail.endswith(b"\n"):
        return {}
    line = tail[:-1].rsplit(b"\n", 1)[-1]
    if len(line) == 65535:
        return {}
    entry = json.loads(line)
    return entry["payload"] if entry["type"] == "event_msg" else {}


def failure(event):
    if event.get("type") != "task_complete":
        return None
    error = event.get("error")
    if not error or error.get("codex_error_info") != "usage_limit_exceeded":
        return None
    turn = str(UUID(event["turn_id"]))
    if event.get("root_turn_id", turn) != turn:
        raise Hold("unexpected subagent turn")
    return turn, reset_time(error["message"], event["completed_at"])


def reserve(thread, turn):
    root = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state"))
    directory = root / "unblocker" / thread
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        (directory / turn).touch(mode=0o600, exist_ok=False)
    except FileExistsError:
        raise Hold("attempt already reserved for this turn") from None


def wait_for_reset(path, failed):
    _, due = failed
    print(f"Quota reset wait until {datetime.fromtimestamp(due).astimezone().isoformat()}",
          file=sys.stderr, flush=True)
    while (delay := due - time.time()) > 0:
        time.sleep(min(delay, 60))
        if failure(latest(path)) != failed:
            raise Hold("turn changed during wait")
    if time.time() - due > 3600 or failure(latest(path)) != failed:
        raise Hold("stale or changed turn")


def execute(prompt, thread=None):
    command = ["codex", "exec"]
    if thread:
        command.extend(["resume", thread])
    command.extend(["--json", "--", prompt])
    started = None
    last = {}
    with subprocess.Popen(command, stdout=subprocess.PIPE, stdin=subprocess.DEVNULL,
                          text=True) as process:
        for line in process.stdout:
            print(line, end="", flush=True)
            event = json.loads(line)
            if event["type"] == "thread.started":
                started = str(UUID(event["thread_id"]))
            last = event
    if not started or (thread and started != thread):
        raise Hold("cannot verify executor identity")
    if process.returncode == 0:
        return started, None
    if process.returncode != 1 or last.get("type") != "turn.failed":
        raise Hold("executor failed outside quota handling")
    return started, last["error"]["message"]


def run_queue(thread, message=None):
    while True:
        path = thread_path(thread)
        event = latest(path)
        failed = failure(event)
        if not failed or (message is not None and message != event["error"]["message"]):
            raise Hold("failure is not a confirmed quota reset")
        wait_for_reset(path, failed)
        if thread_path(thread) != path or failure(latest(path)) != failed:
            raise Hold("thread changed")
        reserve(thread, failed[0])
        thread, message = execute(PROMPT, thread)
        if message is None:
            return


def watch(session, name, thread):
    if not re.fullmatch(r"[a-z][a-z0-9_-]{0,31}", name) or not session or session.startswith("-"):
        raise Hold("use an explicit Herdr session and a unique agent name")

    def agent(action, *args):
        data = subprocess.check_output(["herdr", "--session", session, "agent", action,
                                        name, *args], timeout=20)
        return json.loads(data)["result"]

    def get():
        info = agent("get")["agent"]
        ref = info.get("agent_session") or {}
        if (info["name"] != name or info["agent"] != "codex" or ref.get("kind") != "id"
                or ref.get("value") != thread or info.get("launch_pending")
                or info["agent_status"] not in {"working", "idle", "done"}):
            raise Hold("executor identity or state needs inspection")
        return info

    path = thread_path(thread)
    initial = get()
    pane = initial["pane_id"]
    while True:
        info = get()
        if info["pane_id"] != pane or info["terminal_id"] != initial["terminal_id"]:
            raise Hold("executor moved")
        event = latest(path)
        if info["agent_status"] == "working":
            time.sleep(30)
            continue
        failed = failure(event)
        if not failed:
            print("No confirmed quota stop. Watch ended.")
            return
        wait_for_reset(path, failed)
        read = agent("read", "--source", "visible")["read"]
        visible = " ".join(read["text"].split())
        info = get()
        if (read["pane_id"] != pane or read["source"] != "visible"
                or info["pane_id"] != pane or info["terminal_id"] != initial["terminal_id"]
                or info["agent_status"] not in {"idle", "done"}
                or " ".join(event["error"]["message"].split()) not in visible
                or thread_path(thread) != path or failure(latest(path)) != failed):
            raise Hold("pane or turn changed before submission")
        reserve(thread, failed[0])
        agent("prompt", PROMPT, "--wait", "--until", "working", "--timeout", "10000")
        print("Herdr observed work starting.", flush=True)
        time.sleep(30)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("claude").add_argument("--resume", type=UUID)
    modes.add_parser("exec").add_argument("prompt")
    modes.add_parser("recover").add_argument("thread", type=UUID)
    pane = modes.add_parser("watch")
    pane.add_argument("session")
    pane.add_argument("name")
    pane.add_argument("thread", type=UUID)
    args = parser.parse_args()
    try:
        if args.mode == "claude":
            command = ["claude", "--settings", '{"autoContinueAtUsageLimit":true}']
            if args.resume:
                command.extend(["--resume", str(args.resume)])
            os.execvp("claude", command)
        elif args.mode == "exec":
            thread, message = execute(args.prompt)
            if message is not None:
                run_queue(thread, message)
        elif args.mode == "recover":
            run_queue(str(args.thread))
        else:
            watch(args.session, args.name, str(args.thread))
    except (Hold, ValueError, OSError, sqlite3.Error, subprocess.SubprocessError,
            KeyError, TypeError, AttributeError) as exc:
        print(f"Recovery stopped: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
