"""The Capstone tab: your portfolio project, one step at a time, with its files edited and run on the page.

Steps come from capstone.json. Each step's files start as copies of capstone_starters/ in your profile (profiles/<name>/capstone/, never committed),
and the Python ones run on the same long-lived Spark session as the playground. Tables go to the cluster's data/capstone/ folder.
"""
import logging

from flask import Blueprint, abort, jsonify, render_template, request

import build
import config as C
import learn
import playground

bp = Blueprint("capstone", __name__)
log = logging.getLogger("dash.capstone")

STARTERS = C.ROOT / "capstone_starters"
MINE = C.HOME / "capstone"


def _files():
    """{file name: its entry in capstone.json}. The browser can only name a file listed there."""
    return {f["name"]: f for step in build._read_json(C.ROOT / "capstone.json", []) for f in step["files"]}


def _path(name):
    if name not in _files():
        abort(404, description="Unknown project file.")
    return MINE / name


def _text(name):
    path = _path(name)
    return (path if path.is_file() else STARTERS / name).read_text(encoding="utf-8")


def _save(name, text):
    path = _path(name)
    MINE.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text[:200_000])


@bp.get("/capstone")
def page():
    return render_template("capstone.html", profile=C.PROFILE, token=request.environ["dash.token"])


@bp.get("/api/capstone")
def api_state():
    (C.CLUSTER / "data" / "capstone" / "landing").mkdir(parents=True, exist_ok=True)     # made by you, so you can drop files in it
    steps = learn.steps_of("capstone")
    for step in steps:
        step["files"] = [dict(f, text=_text(f["name"])) for f in step["files"]]
    return jsonify(steps=steps, mine=MINE.relative_to(C.ROOT).as_posix(), data=(C.CLUSTER / "data" / "capstone").relative_to(C.ROOT).as_posix())


@bp.post("/api/capstone/file")
def api_save():
    body = request.get_json(force=True)
    _save(str(body.get("name", "")), str(body.get("text", "")))
    return jsonify(ok=True)


@bp.post("/api/capstone/run")
def api_run():
    body = request.get_json(force=True)
    name, text = str(body.get("name", "")), str(body.get("text", ""))[:100_000]
    _save(name, text)
    if not _files()[name]["run"]:
        abort(404, description="That file is not one that runs.")

    def job():
        result = playground._run(text)
        log.info("capstone run %s -> ok=%s", name, result["ok"])
        return result
    return playground._guarded(job)
