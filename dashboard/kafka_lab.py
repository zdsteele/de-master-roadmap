"""Kafka lab: start a small Kafka in Docker, stream made-up orders through it, and watch partitions, consumers and lag live.
The containers and this page talk through small files in 10_kafka/data."""
import json
import logging
import subprocess
import threading
import time
import uuid

from flask import Blueprint, jsonify, render_template, request

import build
import config as C
import learn

bp = Blueprint("kafka", __name__)
log = logging.getLogger("dash.kafka")

LAB = C.ROOT / "10_kafka"
DATA = LAB / "data"
TOPIC = "orders"
DEFAULTS = {"rate": 1, "key": "city", "slow": False, "consumers": 1, "fraud": False, "outbox": []}
CHOICES = {"rate": (0, 1, 10, 100), "key": ("city", "order_id"), "slow": (False, True), "consumers": (0, 1, 2, 3, 4), "fraud": (False, True)}
_docker = threading.Lock()                            # one docker command at a time
_file = threading.Lock()


def _compose(*args):
    r = subprocess.run(["docker", "compose", *args], cwd=LAB, capture_output=True, encoding="utf-8", errors="replace", timeout=600)
    if r.returncode:
        raise RuntimeError((r.stderr or r.stdout).strip()[-1500:])
    return r.stdout


def _control():
    return {**DEFAULTS, **build._read_json(DATA / "control.json", {})}


def _save(control):
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "control.tmp").write_text(json.dumps(control), encoding="utf-8")
    learn._swap(DATA / "control.tmp", DATA / "control.json")


def _fresh(path, seconds=4):
    """A container that is alive rewrites its file every second. An old file belongs to one that has stopped."""
    try:
        return time.time() - path.stat().st_mtime < seconds
    except OSError:
        return False


def _scale(control):
    _compose("up", "-d", "--no-recreate", "--scale", f"consumer={control['consumers']}", "--scale", f"fraud={int(control['fraud'])}", "consumer", "fraud")


def _guarded(job):
    if not _docker.acquire(blocking=False):
        return jsonify(error="Still working on the last button. Give it a few seconds.")
    try:
        job()
        return jsonify(ok=True)
    except FileNotFoundError:
        return jsonify(error="Docker was not found. Start Docker Desktop, then try again.")
    except subprocess.TimeoutExpired:
        return jsonify(error="That took too long. Check that Docker Desktop is healthy, then try again.")
    except RuntimeError as error:
        log.warning("docker failed: %s", error)
        return jsonify(error=f"Docker could not do that. Is Docker Desktop open?\n{error}")
    finally:
        _docker.release()


@bp.get("/kafka")
def page():
    return render_template("kafka.html", profile=C.PROFILE, token=request.environ["dash.token"])


@bp.get("/api/kafka")
def api_state():
    monitor = DATA / "monitor.json"
    up = _fresh(monitor)
    workers = [build._read_json(p, None) for p in sorted((DATA / "status").glob("*.json")) if _fresh(p)] if up else []
    return jsonify(up=up, control=_control(), monitor=build._read_json(monitor, {}) if up else {}, workers=[w for w in workers if w])


@bp.post("/api/kafka/start")
def api_start():
    def job():
        with _file:
            _save(dict(DEFAULTS))
        _compose("up", "-d", "--build", "--scale", "consumer=1", "--scale", "fraud=0")
        log.info("kafka lab started")
    return _guarded(job)


@bp.post("/api/kafka/stop")
def api_stop():
    """Removes the containers, and with them every message: the next start is clean."""
    def job():
        _compose("down", "--timeout", "5")
        (DATA / "monitor.json").unlink(missing_ok=True)
        log.info("kafka lab stopped")
    return _guarded(job)


@bp.post("/api/kafka/set")
def api_set():
    """Only the listed values are accepted: nothing typed in the browser reaches a command line."""
    body = request.get_json(force=True)
    changes = {k: v for k, v in body.items() if k in CHOICES and v in CHOICES[k]}

    def job():
        with _file:
            before = _control()
            control = {**before, **changes}
            _save(control)
        if (control["consumers"], control["fraud"]) != (before["consumers"], before["fraud"]):
            _scale(control)
    return _guarded(job)


@bp.post("/api/kafka/send")
def api_send():
    body = request.get_json(force=True)
    message = {"id": uuid.uuid4().hex, "key": str(body.get("key", ""))[:40], "value": str(body.get("value", ""))[:120]}
    with _file:
        control = _control()
        control["outbox"] = (control["outbox"] + [message])[-5:]
        _save(control)
    return jsonify(ok=True, id=message["id"])


@bp.post("/api/kafka/replay")
def api_replay():
    """Move the ingest group back to the oldest message: stop its consumers, move the bookmark, start them again."""
    def job():
        control = _control()
        _compose("up", "-d", "--no-recreate", "--scale", "consumer=0", "consumer")
        for attempt in range(10):                     # Kafka only moves the bookmark once the group is empty
            out = _compose("exec", "-T", "kafka", "/opt/kafka/bin/kafka-consumer-groups.sh", "--bootstrap-server", "kafka:9092",
                           "--group", "ingest", "--topic", TOPIC, "--reset-offsets", "--to-earliest", "--execute")
            if "NEW-OFFSET" in out:
                break
            time.sleep(1.5)
        _scale(control)
        if "NEW-OFFSET" not in out:
            raise RuntimeError("The group was not empty yet. Try Replay again in a few seconds.")
    return _guarded(job)
