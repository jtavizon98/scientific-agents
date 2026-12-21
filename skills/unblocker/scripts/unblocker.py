"""Session-bound Stop hook for Codex and Claude Code. Python 3.10+."""
import argparse
import json
import re
from pathlib import Path
import shlex
import sqlite3
import subprocess
import sys
import time

READY = re.compile(r"\[\[unblocker:ready:([a-zA-Z0-9._-]{1,80})\]\]")
QUESTION = "[[unblocker:question]]\n"
RESUME = "Resume your queue per BRIEF.md."


def initialize(path, client, session):
    if not session.strip():
        raise ValueError("empty session")
    path.touch(mode=0o600, exist_ok=False)
    with sqlite3.connect(path) as db:
        db.execute("""CREATE TABLE watch (
            client TEXT, session TEXT, cwd TEXT, mode TEXT, expires INTEGER,
            last_event TEXT, updated INTEGER)""")
        db.execute("INSERT INTO watch VALUES (?, ?, ?, 'observe', 0, 'registered', ?)",
                   (client, session, str(Path.cwd()), int(time.time())))
        db.execute("CREATE TABLE checkpoints (name TEXT PRIMARY KEY, requested INTEGER DEFAULT 0)")
        db.execute("CREATE TABLE questions (body TEXT PRIMARY KEY, delivery TEXT)")


def record(db, event, mode=None, expires=None):
    db.execute("""UPDATE watch SET last_event=?, updated=?,
                  mode=coalesce(?,mode), expires=coalesce(?,expires)""",
               (event, int(time.time()), mode, expires))


def stop_reason(client, event):
    """Require affirmative evidence. Never parse prose or a transcript."""
    if event.get("stop_hook_active") is not False:
        return "continued or unknown stop"
    turn = event.get("turn_id")
    if client == "codex" and (not isinstance(turn, str) or not turn.strip()):
        return "missing turn"
    for field in ("background_tasks", "session_crons"):
        if event.get(field, None if client == "claude" else []) != []:
            return "live or unknown work"
    return "ready"


def hook(db, watch, event, relay):
    if (watch["mode"] == "dismissed" or event.get("session_id") != watch["session"]
            or event.get("agent_id") or event.get("agent_type")):
        return {}
    if event.get("cwd") != watch["cwd"]:
        record(db, "directory changed", "held")
        return {}
    name = event.get("hook_event_name")
    if name != "Stop":
        record(db, name if name in {"PermissionRequest", "Interrupt", "StopFailure"}
               else "unknown event", "held")
        return {}

    message = event.get("last_assistant_message")
    active = (watch["mode"] == "armed" and
              watch["updated"] <= time.time() < watch["expires"])
    if isinstance(message, str) and message.startswith(QUESTION):
        body = message[len(QUESTION):]
        record(db, "question", "held")
        if body.strip():
            send = active and relay is not None
            new = db.execute("INSERT OR IGNORE INTO questions VALUES (?, ?)",
                             (body, "unconfirmed" if send else "local")).rowcount
            if new and send:
                # Reserve before delivery. A crash must never repeat an external action.
                db.commit()
                try:
                    result = subprocess.run([relay], input=body.encode(), timeout=5,
                                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    state = "accepted" if result.returncode == 0 else "failed"
                except (OSError, subprocess.TimeoutExpired):
                    state = "unconfirmed"
                db.execute("UPDATE questions SET delivery=? WHERE body=?", (state, body))
        return {}

    if watch["mode"] == "held":
        return {}
    if watch["mode"] == "armed" and not active:
        record(db, "expired", "held")
        return {}
    checkpoint = READY.fullmatch(message) if isinstance(message, str) else None
    if not checkpoint:
        record(db, "ordinary stop", "held" if active else None)
        return {}
    new = db.execute("INSERT OR IGNORE INTO checkpoints(name) VALUES (?)",
                     (checkpoint[1],)).rowcount
    reason = stop_reason(watch["client"], event)
    if reason != "ready":
        record(db, reason, "held" if active else None)
        return {}
    if not new:
        return {}
    if active:
        db.execute("UPDATE checkpoints SET requested=1 WHERE name=?", (checkpoint[1],))
        record(db, "continuation requested")
        return {"decision": "block", "reason": RESUME}
    record(db, "ready")
    return {}


def hook_config(args, client):
    command = [sys.executable, str(Path(__file__).resolve()), str(args.database.absolute()), "hook"]
    if args.relay:
        command.extend(["--relay", str(args.relay)])
    events = ["Stop", "PermissionRequest", "Interrupt" if client == "codex" else "StopFailure"]
    action = {"type": "command", "command": shlex.join(command)}
    return {"hooks": {name: [{"hooks": [action]}] for name in events}}


def run(args):
    if args.action == "init":
        initialize(args.database, args.client, args.session)
        return
    event = json.load(sys.stdin) if args.action == "hook" else None
    if args.action == "hook" and not isinstance(event, dict):
        raise ValueError("expected hook object")
    with sqlite3.connect(args.database.absolute().as_uri() + "?mode=rw", uri=True) as db:
        db.row_factory = sqlite3.Row
        db.execute("BEGIN IMMEDIATE")
        watch = db.execute("SELECT * FROM watch").fetchone()
        if watch is None:
            raise ValueError("uninitialized database")
        if args.action == "config":
            print(json.dumps(hook_config(args, watch["client"]), indent=2))
        elif args.action == "status":
            if watch["mode"] == "armed" and time.time() >= watch["expires"]:
                watch = {**dict(watch), "mode": "expired"}
            requested = [row[0] for row in db.execute(
                "SELECT name FROM checkpoints WHERE requested=1")]
            print(json.dumps({**dict(watch), "requested": requested, "questions": [
                dict(q) for q in db.execute("SELECT * FROM questions")]}))
        elif args.action == "dismiss":
            record(db, "dismissed", "dismissed")
        elif args.action == "arm":
            if (watch["mode"] != "observe" or watch["last_event"] != "ready"
                    or watch["cwd"] != str(Path.cwd())
                    or not 0 <= time.time() - watch["updated"] < 3600):
                raise ValueError("need a recent observed ready stop in the registered directory")
            record(db, "armed", "armed", int(time.time()) + 3600)
        else:
            reply = hook(db, watch, event, args.relay)
    if args.action == "hook":
        print(json.dumps(reply))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    commands = parser.add_subparsers(dest="action", required=True)
    init = commands.add_parser("init")
    init.add_argument("client", choices=["codex", "claude"])
    init.add_argument("session")
    for action in ("status", "arm", "dismiss"):
        commands.add_parser(action)
    for action in ("hook", "config"):
        commands.add_parser(action).add_argument("--relay", type=Path)
    args = parser.parse_args()
    try:
        if args.action in ("hook", "config") and args.relay and not args.relay.is_absolute():
            raise ValueError("relay path must be absolute")
        run(args)
    except (ValueError, sqlite3.Error, OSError) as exc:
        print(f"unblocker: {exc}", file=sys.stderr)
        if args.action == "hook":
            print("{}")
        else:
            return 1


if __name__ == "__main__":
    sys.exit(main())
