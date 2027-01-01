"""Spark playground: write any PySpark, run it on a session that stays up (so its Spark UI does too), and download real datasets to use."""
import csv
import json
import logging
import os
import secrets
import subprocess
import threading
import time
import urllib.request
import uuid
import zipfile

from flask import Blueprint, abort, jsonify, render_template, request

import build
import config as C
import kaggle_data                                    # tools/ is on the path (config.py)
import learn

bp = Blueprint("playground", __name__)
log = logging.getLogger("dash.playground")

CONTROL = C.CLUSTER / "data" / "play_control"
SAVED = C.PROGRESS / "playground.py"                  # your editor, kept in your profile
TAXI = C.CLUSTER / "data" / "external" / "taxi"       # downloaded data; data/ is never committed
TAXI_FILES = {                                        # New York City TLC trip records, the official public files (no account needed)
    "yellow_tripdata_2024-01.parquet": "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet",
    "taxi_zone_lookup.csv": "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv",
}
TRAINS = C.CLUSTER / "data" / "external" / "japan_stations"
# Japan's Ministry of Land, Infrastructure, Transport and Tourism, "National Land Numerical Information": riders per station per day (CC BY 4.0)
TRAINS_URL = "https://nlftp.mlit.go.jp/ksj/gml/data/S12/S12-25/S12-25_GML.zip"
YEARS = range(2011, 2025)
KAGGLE = {"tokyo": "chetanism/foursquare-nyc-and-tokyo-checkin-dataset",        # needs your own token in secrets/ (tools/kaggle_data.py)
          "property": "nishiodens/japan-real-estate-transaction-prices"}
SECONDS = 300                                         # a run is stopped after this long
_running = threading.Lock()


def have():
    return {"taxi": all((TAXI / name).is_file() for name in TAXI_FILES), "trains": (TRAINS / "station_riders.csv").is_file(),
            **{name: (kaggle_data.DATA / ref.split("/")[1] / ".complete").is_file() for name, ref in KAGGLE.items()}}


def download_taxi():
    """Each file is written under a temporary name first, so a broken download is never mistaken for a whole one."""
    TAXI.mkdir(parents=True, exist_ok=True)
    for name, url in TAXI_FILES.items():
        if not (TAXI / name).is_file():
            part = TAXI / (name + ".part")
            urllib.request.urlretrieve(url, part)
            part.replace(TAXI / name)


def stations_to_csv(archive, target):
    """The government file has one record per station and line, with a block of four columns for each year (the fourth is riders per day).
    Turn it into one plain row per station, line and year, leaving out years with no published number."""
    with zipfile.ZipFile(archive) as z:
        name = next(n for n in z.namelist() if n.endswith(".geojson") and "UTF-8" in n)
        stations = json.loads(z.read(name).decode("utf-8"))["features"]
    part = target.with_suffix(".part")
    with open(part, "w", encoding="utf-8", newline="") as f:
        out = csv.writer(f)
        out.writerow(["station", "operator", "line", "lat", "lon", "year", "riders_per_day"])
        for s in stations:
            p, points = s["properties"], s["geometry"]["coordinates"]
            lon, lat = points[len(points) // 2][:2]
            for year in YEARS:
                riders = p.get(f"S12_{9 + 4 * (year - 2011):03d}")
                if riders:
                    out.writerow([p["S12_001"], p["S12_002"], p["S12_003"], round(lat, 5), round(lon, 5), year, int(riders)])
    part.replace(target)


def download_trains():
    TRAINS.mkdir(parents=True, exist_ok=True)
    archive = TRAINS / "S12-25_GML.zip"
    if not archive.is_file():
        part = TRAINS / "download.part"
        urllib.request.urlretrieve(TRAINS_URL, part)
        part.replace(archive)
    stations_to_csv(archive, TRAINS / "station_riders.csv")


def _run(code):
    """Hand the code to play_server.py and wait for it. -> {ok, output, run} or {error}"""
    CONTROL.mkdir(parents=True, exist_ok=True)
    number = uuid.uuid4().hex
    (CONTROL / "request.tmp").write_text(json.dumps({"id": number, "code": code}), encoding="utf-8")
    learn._swap(CONTROL / "request.tmp", CONTROL / "request.json")
    started = learn._compose("up", "-d", "spark-play")
    if started.returncode:
        return {"ok": False, "output": (started.stdout + started.stderr)[-6000:]}
    begun = time.time()
    while time.time() - begun < SECONDS:
        answer = build._read_json(CONTROL / "response.json", {})
        if answer.get("id") == number:
            return {"ok": answer["ok"], "run": answer["run"], "output": "\n".join(l for l in answer["output"].splitlines() if not l.startswith('{"ts":')), "seconds": round(time.time() - begun, 1)}
        time.sleep(0.4)
        if time.time() - begun > 15 and not learn._compose("ps", "-q", "--status", "running", "spark-play").stdout.strip():
            return {"ok": False, "output": "The Spark session stopped. It may have run out of memory.\n" + learn._compose("logs", "--tail", "30", "spark-play").stdout[-4000:]}
    stop()
    return {"ok": False, "output": f"Stopped after {SECONDS} seconds. The next Run starts a fresh Spark session."}


def stop():
    """Forget the waiting request (or the next session would run it again) and remove the container."""
    (CONTROL / "request.json").unlink(missing_ok=True)
    learn._compose("rm", "-sf", "spark-play")


def _guarded(job):
    if not _running.acquire(blocking=False):
        return jsonify(error="Something is still running. Wait for it to finish.")
    try:
        return jsonify(job())
    except FileNotFoundError:
        return jsonify(error="Docker was not found. Start Docker Desktop, then try again.")
    except subprocess.TimeoutExpired:
        return jsonify(error="That took too long and was stopped. Check that Docker Desktop is healthy.")
    finally:
        _running.release()


@bp.get("/playground")
def page():
    return render_template("playground.html", profile=C.PROFILE, token=request.environ["dash.token"])


@bp.get("/api/playground")
def api_state():
    return jsonify(code=SAVED.read_text(encoding="utf-8") if SAVED.is_file() else "", have=have())


@bp.post("/api/playground/run")
def api_run():
    code = str(request.get_json(force=True).get("code", ""))[:100_000]
    SAVED.parent.mkdir(parents=True, exist_ok=True)
    SAVED.write_text(code, encoding="utf-8")

    def job():
        result = _run(code)
        log.info("playground run -> ok=%s", result["ok"])
        return result
    return _guarded(job)


def jupyter_link():
    """Start Jupyter Lab (first time: builds its image) and return its address. The token is random and stays on this computer."""
    kept = C.PROGRESS / "jupyter_token"
    token = kept.read_text(encoding="utf-8").strip() if kept.is_file() else secrets.token_hex(16)
    kept.parent.mkdir(parents=True, exist_ok=True)
    kept.write_text(token, encoding="utf-8")
    for folder in ("notebooks", "data"):                          # made by you, not by Docker, so you can edit what is inside
        (C.CLUSTER / folder).mkdir(exist_ok=True)
    env = dict(os.environ, JUPYTER_TOKEN=token)
    for command in (["build", "spark-master"], ["--profile", "jupyter", "up", "-d", "--build", "jupyter"]):
        r = subprocess.run(["docker", "compose", *command], cwd=C.CLUSTER, env=env, capture_output=True, encoding="utf-8", errors="replace", timeout=900)
        if r.returncode:
            return {"error": "Jupyter could not start:\n" + (r.stderr or r.stdout)[-3000:]}
    for _ in range(60):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:8888/api/status?token={token}", timeout=2).close()
            return {"url": f"http://127.0.0.1:8888/lab/tree/notebooks/lessons/01_delta_files.ipynb?token={token}"}
        except OSError:
            time.sleep(1)
    return {"error": "Jupyter started but is not answering yet. Press the button again in a few seconds."}


@bp.post("/api/playground/jupyter")
def api_jupyter():
    return _guarded(jupyter_link)


@bp.post("/api/playground/restart")
def api_restart():
    return _guarded(lambda: stop() or {"ok": True})


@bp.post("/api/playground/download/<name>")
def api_download(name):
    get = {"taxi": download_taxi, "trains": download_trains}.get(name) or (name in KAGGLE and (lambda: kaggle_data.download(KAGGLE[name])))
    if not get:
        abort(404, description="Unknown dataset.")

    def job():
        try:
            get()
        except SystemExit as error:                   # the Kaggle tool stops with a message: no token, or Kaggle refused
            return {"error": str(error)}
        except (OSError, zipfile.BadZipFile, ValueError, KeyError, StopIteration) as error:
            log.warning("download %s failed: %s", name, error)
            return {"error": f"The download failed: {error}"}
        return {"ok": True}
    return _guarded(job)
