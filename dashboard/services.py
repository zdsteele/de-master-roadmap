"""The "what is running" box: shows which containers each page needs, with Start and Stop buttons."""
import logging
import subprocess
import threading

from flask import Blueprint, abort, jsonify

import config as C
import kafka_lab
import learn
import playground

bp = Blueprint("services", __name__)
log = logging.getLogger("dash.services")
_busy = threading.Lock()


def _run(folder, *args):
    r = subprocess.run(["docker", "compose", *args], cwd=folder, capture_output=True, encoding="utf-8", errors="replace", timeout=600)
    if r.returncode:
        raise RuntimeError((r.stderr or r.stdout).strip()[-800:])


def _cluster(*args):
    _run(C.CLUSTER, *args)


def _start_play():
    (playground.CONTROL / "request.json").unlink(missing_ok=True)      # or the new session would run your last code again
    _cluster("up", "-d", "spark-play")


def _start_walk():
    (learn.CONTROL / "request.json").unlink(missing_ok=True)
    _cluster("up", "-d", "spark-walk")


def _stop_walk():
    (learn.CONTROL / "request.json").unlink(missing_ok=True)
    _cluster("rm", "-sf", "spark-walk")


def _start_jupyter():
    result = playground.jupyter_link()
    if "error" in result:
        raise RuntimeError(result["error"])
    return result["url"]


def _start_kafka():
    kafka_lab._save(dict(kafka_lab.DEFAULTS))                          # the same clean start as the Start button on the Kafka page
    kafka_lab._compose("up", "-d", "--build", "--scale", "consumer=1", "--scale", "fraud=0")


WORKERS = ["spark-worker-1", "spark-worker-2", "spark-worker-3"]
# id -> (name shown, containers that must be up, start, stop)
SERVICES = {
    "spark": ("Spark", ["spark-master", "spark-history"], lambda: _cluster("up", "-d", "spark-master", "spark-history"),
              lambda: _cluster("stop", "spark-master", "spark-history")),
    "workers": ("3 Spark workers", WORKERS, lambda: _cluster("up", "-d", "spark-master", *WORKERS), lambda: _cluster("stop", *WORKERS)),
    "play": ("Playground session", ["spark-play"], _start_play, playground.stop),
    "walk": ("Table walkthrough session", ["spark-walk"], _start_walk, _stop_walk),
    "jupyter": ("Jupyter Lab", ["spark-jupyter"], _start_jupyter, lambda: _cluster("--profile", "jupyter", "stop", "jupyter")),
    "sql": ("Postgres (SQL)", ["sql-practice-pg"], lambda: _run(C.ROOT / "02_sql", "up", "-d", "--wait"), lambda: _run(C.ROOT / "02_sql", "stop")),
    "kafka": ("Kafka lab", ["de-roadmap-kafka-kafka-1", "de-roadmap-kafka-generator-1"], _start_kafka, lambda: kafka_lab._compose("down", "--timeout", "5")),
}


@bp.get("/api/services")
def api_state():
    try:
        r = subprocess.run(["docker", "ps", "--format", "{{.Names}}"], capture_output=True, encoding="utf-8", timeout=15)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return jsonify(docker=False, services={})
    if r.returncode:
        return jsonify(docker=False, services={})
    up = set(r.stdout.split())
    return jsonify(docker=True, services={key: {"name": name, "running": all(c in up for c in needed)} for key, (name, needed, *_) in SERVICES.items()})


@bp.post("/api/services/<key>/<action>")
def api_action(key, action):
    if key not in SERVICES or action not in ("start", "stop"):
        abort(404, description="Unknown service.")
    if not _busy.acquire(blocking=False):
        return jsonify(error="Still working on the last button.")
    try:
        url = SERVICES[key][2 if action == "start" else 3]()           # the browser only picks from the fixed list above
        log.info("%s %s", action, key)
        return jsonify(ok=True, url=url if isinstance(url, str) else "")
    except FileNotFoundError:
        return jsonify(error="Docker was not found. Start Docker Desktop, then try again.")
    except (RuntimeError, subprocess.TimeoutExpired) as error:
        log.warning("%s %s failed: %s", action, key, error)
        return jsonify(error=str(error)[-800:])
    finally:
        _busy.release()
