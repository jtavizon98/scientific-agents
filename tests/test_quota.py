"""Simulated native usage events and an isolated local Herdr adapter."""
import importlib.util
import json
from datetime import datetime
from pathlib import Path
import sqlite3
import sys
import subprocess
from uuid import uuid4

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/unblocker/scripts/quota.py"
spec = importlib.util.spec_from_file_location("quota", SCRIPT)
quota = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quota)
PREFIX = "You’ve hit your usage limit. Visit the usage page or try again at "


@pytest.mark.parametrize("clock,expected", [
    ("12:18 AM", "2026-12-22 00:19"), ("12:59 PM", "2026-12-22 13:00"),
    ("Dec 24th, 2026 9:17 PM", "2026-12-24 21:18"),
    ("Jan 1st, 2027 12:00 AM", "2027-01-01 00:01")
])
def test_local_reset(clock, expected):
    end = datetime(2026, 12, 22, 0, 15).timestamp()
    assert quota.reset_time(PREFIX + clock + ".", end) == datetime.fromisoformat(expected).timestamp()


@pytest.fixture
def limited(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("CODEX_HOME", str(tmp_path))
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path))
    thread, turn = str(uuid4()), str(uuid4())
    path = tmp_path / "sessions" / f"rollout-test-{thread}.jsonl"
    path.parent.mkdir()
    with sqlite3.connect("state_5.sqlite") as db:
        db.execute("CREATE TABLE threads(id,rollout_path,cwd,archived)")
        db.execute("INSERT INTO threads VALUES(?,?,?,0)", (thread, str(path), str(tmp_path)))
    error = dict(message=PREFIX+"3:00 PM.", codex_error_info="usage_limit_exceeded")
    event = dict(type="task_complete", turn_id=turn, error=error,
                 completed_at=datetime(2026, 12, 22, 14, 58).timestamp())
    def write():
        path.write_text(json.dumps(dict(type="event_msg", payload=event))+"\n")
    write()
    now = [event["completed_at"]]
    monkeypatch.setattr(quota.time, "time", lambda: now[0])
    monkeypatch.setattr(quota.time, "sleep", lambda delay: now.__setitem__(0, now[0]+delay))
    return thread, event, write, now


def test_same_thread_after_reset_and_no_duplicate(limited, monkeypatch):
    thread, event, write, now = limited
    calls = []
    def execute(prompt, target):
        calls.append((now[0], target))
        return target, None
    monkeypatch.setattr(quota, "execute", execute)
    quota.run_queue(thread)
    with pytest.raises(quota.Hold):
        quota.run_queue(thread)
    assert calls == [(datetime(2026, 12, 22, 15, 1).timestamp(), thread)]


@pytest.mark.parametrize("case", ["changed", "cancelled", "other", "malformed", "stale"])
def test_no_retry(limited, monkeypatch, case):
    thread, event, write, now = limited
    if case == "changed":
        def interrupt(delay):
            event["type"] = "task_started"
            write()
        monkeypatch.setattr(quota.time, "sleep", interrupt)
    elif case == "cancelled":
        event["type"] = "turn_aborted"
    elif case == "other":
        event["error"]["codex_error_info"] = "permission_denied"
    elif case == "stale":
        now[0] += 86400
    else:
        event["error"]["message"] = "Rate limited. Retry later."
    write()
    monkeypatch.setattr(quota, "execute", lambda *a: pytest.fail("unexpected launch"))
    with pytest.raises(quota.Hold):
        quota.run_queue(thread)


@pytest.mark.parametrize("case", ["working", "blocked", "replaced", "hidden"])
def test_herdr(limited, monkeypatch, case):
    thread, event, write, now = limited
    prompts = []
    def herdr(command, **kwargs):
        action = command[4]
        if action == "get":
            ref = dict(kind="id", value="changed" if case == "replaced" else thread)
            info = dict(name="worker", pane_id="w1:p2", terminal_id="t1", agent="codex",
                        agent_session=ref, agent_status="blocked" if case == "blocked" else "done")
            return json.dumps(dict(result=dict(agent=info)))
        if action == "read":
            text = "" if case == "hidden" else event["error"]["message"]
            return json.dumps(dict(result=dict(read=dict(pane_id="w1:p2", source="visible", text=text))))
        assert action == "prompt"
        prompts.append(command[5:7])
        event["error"] = None
        write()
        return '{"result":{}}'
    monkeypatch.setattr(subprocess, "check_output", herdr)
    if case == "working":
        quota.watch("lab", "worker", thread)
        assert prompts == [["worker", quota.PROMPT]]
    else:
        with pytest.raises(quota.Hold):
            quota.watch("lab", "worker", thread)
        assert not prompts


def test_claude_session_only(monkeypatch):
    calls = []
    monkeypatch.setattr(sys, "argv", ["quota.py", "claude"])
    monkeypatch.setattr("os.execvp", lambda name, args: calls.append(args))
    quota.main()
    assert calls == [["claude", "--settings", '{"autoContinueAtUsageLimit":true}']]


def test_no_default_executor():
    assert subprocess.run([sys.executable, SCRIPT], capture_output=True).returncode == 2
