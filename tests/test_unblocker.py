"""Synthetic Stop events, with no external clients or relay required."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/unblocker/scripts/unblocker.py"
READY = "[[unblocker:ready:stage2]]"


@pytest.fixture
def watch(tmp_path):
    def cli(*args, event=None, ok=True):
        result = subprocess.run([sys.executable, SCRIPT, tmp_path / "watch.db", *args],
                                input=json.dumps(event), cwd=tmp_path,
                                capture_output=True, text=True)
        assert (result.returncode == 0) == ok, result.stderr
        return json.loads(result.stdout) if result.stdout else None

    def stop(*options, **fields):
        event = dict(session_id="test", cwd=str(tmp_path), hook_event_name="Stop",
                     stop_hook_active=False, last_assistant_message=READY,
                     turn_id="turn-2", background_tasks=[], session_crons=[])
        return cli("hook", *options, event={**event, **fields})

    def arm(client="codex"):
        cli("init", client, "test")
        cli("arm", ok=False)
        assert stop(last_assistant_message="[[unblocker:ready:probe]]", turn_id="turn-1") == {}
        cli("arm")

    return cli, stop, arm


@pytest.mark.parametrize("client", ["codex", "claude"])
def test_claim_once_across_processes(watch, client):
    cli, stop, arm = watch
    arm(client)
    assert stop(session_id="other") == {}
    assert stop(agent_id="worker") == {}
    assert stop(last_assistant_message="[[unblocker:ready:probe]]") == {}
    with ThreadPoolExecutor(3) as pool:
        replies = list(pool.map(lambda _: stop(), range(3)))
    assert [r for r in replies if r] == [
        {"decision": "block", "reason": "Resume your queue per BRIEF.md."}]
    assert stop(stop_hook_active=True, last_assistant_message="[[unblocker:ready:stage3]]") == {}
    assert cli("status")["requested"] == ["stage2"]
    assert cli("status")["mode"] == "held"


@pytest.mark.parametrize("fields", [
    {"hook_event_name": "PermissionRequest"}, {"hook_event_name": "Interrupt"},
    {"hook_event_name": "StopFailure"}, {"cwd": "/elsewhere"},
    {"background_tasks": [{"type": "shell"}]}, {"session_crons": [{}]},
    {"stop_hook_active": None}, {"turn_id": None}, {"last_assistant_message": None},
    {"last_assistant_message": "Example " + READY},
])
def test_hold_survives_late_ready(watch, fields):
    cli, stop, arm = watch
    arm()
    assert stop(**fields) == {}
    assert stop(last_assistant_message="[[unblocker:ready:late]]") == {}
    assert cli("status")["mode"] == "held"
    cli("arm", ok=False)


def test_missing_claude_registry(watch, tmp_path):
    cli, stop, arm = watch
    arm("claude")
    assert cli("hook", event=dict(session_id="test", cwd=str(tmp_path),
               hook_event_name="Stop", stop_hook_active=False, last_assistant_message=READY)) == {}
    assert cli("status")["mode"] == "held"


@pytest.mark.parametrize("code,state", [(0, "accepted"), (1, "failed"), (None, "unconfirmed")])
def test_verbatim_delivery_and_replay(watch, tmp_path, code, state):
    cli, stop, arm = watch
    arm()
    relay = tmp_path / "relay"
    if code is not None:
        relay.write_text(f"#!/bin/sh\ncat >> received\nexit {code}\n")
        relay.chmod(0o700)
    body = "1. Which?\n  $(echo test) 'β'\n"
    for _ in range(2):
        assert stop("--relay", relay, last_assistant_message="[[unblocker:question]]\n" + body) == {}
    if code is not None:
        assert (tmp_path / "received").read_text() == body
    assert cli("status")["questions"] == [{"body": body, "delivery": state}]
    assert stop() == {}


def test_dismissal_and_unregistered_input(watch):
    cli, stop, arm = watch
    assert stop() == {}
    arm()
    cli("init", "claude", "other", ok=False)
    cli("dismiss")
    assert stop() == {}
    assert cli("status")["mode"] == "dismissed"


@pytest.mark.parametrize("client,extra", [("codex", "Interrupt"), ("claude", "StopFailure")])
def test_config_runs_without_installing(watch, client, extra, tmp_path):
    import shlex

    cli, stop, arm = watch
    cli("init", client, "test")
    entries = cli("config", "--relay", tmp_path / "with spaces")["hooks"]
    assert set(entries) == {"Stop", "PermissionRequest", extra}
    command = shlex.split(entries["Stop"][0]["hooks"][0]["command"])
    assert command[-1] == str(tmp_path / "with spaces")
    event = dict(session_id="test", cwd=str(tmp_path), hook_event_name="Stop",
                 stop_hook_active=False, last_assistant_message=READY,
                 turn_id="turn", background_tasks=[], session_crons=[])
    reply = subprocess.check_output(command, input=json.dumps(event), text=True)
    assert json.loads(reply) == {}
    assert cli("status")["last_event"] == "ready"


def test_expired_arm(watch, tmp_path):
    import sqlite3

    cli, stop, arm = watch
    arm()
    with sqlite3.connect(tmp_path / "watch.db") as db:
        db.execute("UPDATE watch SET expires=0")
    assert cli("status")["mode"] == "expired"
    assert stop() == {}
    assert cli("status")["mode"] == "held"
