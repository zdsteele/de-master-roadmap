"""Start here + guided lessons: one step at a time, with the book page, a Run button and questions."""
import json
import logging
import re
import shutil
import subprocess
import threading

from flask import Blueprint, abort, jsonify, render_template, request, send_file

import build
import config as C
import metrics
import problems

bp = Blueprint("learn", __name__)
log = logging.getLogger("dash.learn")

BOOK = C.ROOT / "books" / "delta_lake_definitive_guide" / "book.pdf"
BOOK_URL = "https://www.databricks.com/sites/default/files/2024-11/delta-lake-the-definitive-guide-by-o-reilly.pdf"
SPARK = C.ROOT / "04_spark_mastery"
ANSWERS = C.PROGRESS / "answers.json"
TRACKS = {"delta": "Delta Lake", "sql": "SQL", "model": "Data modeling", "spark": "Spark deep dive"}
NOISE = re.compile(r" (INFO|WARN) |^WARNING|log4j|SLF4J|^Setting default|^Using Spark|^To adjust logging|^\[Stage")
_running = threading.Lock()       # one Spark job at a time: they share port 4040 and the practice data folder


def _spark_steps():
    steps = []
    for path in sorted(SPARK.glob("[0-9]*.md")):
        number, text = path.name[:2], path.read_text(encoding="utf-8")
        lab = next(iter(sorted((SPARK / "labs").glob(f"lab{number}_*.py"))), None)
        tasks = [{"type": "lesson", "text": "Read the lesson below.", "body": text.partition("\n")[2]}]
        if lab:
            tasks += [{"type": "answer", "text": "Before running anything: what do you think the lab will print?"},
                      {"type": "run", "script": lab.name, "text": "Click Run, then compare with your guess."}]
        tasks.append({"type": "answer", "text": "Answer the questions at the end of the lesson, without looking. Then ask Claude to check them."})
        steps.append({"id": f"spark-{number}", "title": text.partition("\n")[0].split("\u2014")[-1].strip("# "), "why": "", "tasks": tasks})
    return steps


def _sql_steps():
    """One step per SQL question: the plain-English version from 02_sql/guide.json, graded by the same runner as the code problems."""
    text = (C.ROOT / "02_sql" / "solutions.sql").read_text(encoding="utf-8")
    answers = {int(m[1]): m[2].strip() for m in re.finditer(r"^--@Q(\d+)\s*$(.*?)(?=^--@Q|\Z)", text, re.S | re.M)}
    steps = []
    for q in build._read_json(C.ROOT / "02_sql" / "guide.json", []):
        item = problems.find(f"02_sql::Q{q['n']}")
        passed = bool(item) and metrics.practice_state(item)["status"] == "PASS"
        steps.append({"id": f"sql-{q['n']:02d}", "title": q["title"], "why": "New idea: " + q["idea"], "tasks": [
            {"type": "sql", "text": q["plain"], "key": f"02_sql::Q{q['n']}", "columns": q["columns"], "tables": q["tables"], "hint": q["hint"],
             "solution": answers.get(q["n"], ""), "passed": passed},
            {"type": "answer", "text": "Explain your query in one or two plain sentences, as if to a friend."}]})
    return steps


def _model_steps():
    steps = build._read_json(C.ROOT / "07_data_modeling" / "guide.json", [])
    models = {e["id"]: e["answer"] for e in build.content()["exercises"]}
    for step in steps:
        for task in step["tasks"]:
            if task["type"] == "compare":
                task["body"] = models.get(task["exercise"], "")
    return steps


def steps_of(track):
    """A track's steps, each task tagged with a stable id and your saved tick and answer."""
    if track not in TRACKS:
        abort(404, description="Unknown track.")
    steps = {"delta": lambda: build._read_json(build.PATH, []), "spark": _spark_steps, "sql": _sql_steps, "model": _model_steps}[track]()
    done, answers = build._read_json(build.CHECKS, {}), build._read_json(ANSWERS, {})
    for step in steps:
        for n, task in enumerate(step["tasks"], 1):
            task["id"] = f"{step['id']}:{n}"
            task["done"] = done.get(task["id"], task.get("passed", False))
            task["mine"] = answers.get(task["id"], "")
        step["done"] = all(t["done"] for t in step["tasks"])
    return steps


def _task(task_id, kind=None):
    """Look a task up by id. The browser only ever sends ids, never file names or commands."""
    for track in TRACKS:
        for step in steps_of(track):
            for task in step["tasks"]:
                if task["id"] == task_id and kind in (None, task["type"]):
                    return track, task
    abort(404, description="Unknown task.")


def _page(view, track=""):
    return render_template("learn.html", view=view, track=track, token=request.environ["dash.token"], profile=C.PROFILE)


@bp.get("/")
def start():
    return _page("start")


@bp.get("/learn/<track>")
def learn(track):
    if track not in TRACKS:
        abort(404, description="Unknown track.")
    return _page("track", track)


@bp.get("/book")
def book():
    if not BOOK.exists():
        return render_template("nobook.html", url=BOOK_URL, where=BOOK.relative_to(C.ROOT).as_posix()), 404
    return send_file(BOOK, mimetype="application/pdf")


@bp.get("/api/start")
def api_start():
    queue = metrics.stats()["queue"]
    tracks = {}
    for track, name in TRACKS.items():
        steps = steps_of(track)
        current = next((i for i, s in enumerate(steps) if not s["done"]), len(steps) - 1)
        tracks[track] = {"name": name, "number": current + 1, "total": len(steps), "title": steps[current]["title"],
                         "ticked": sum(t["done"] for t in steps[current]["tasks"]), "tasks": len(steps[current]["tasks"])}
    content = build.content()
    pending = {key: next((i["title"] for i in content[key] if not i["done"]), None) for key in ("exercises", "prompts")}
    return jsonify(tracks=tracks, new_today=queue["new_today"], new_goal=queue["new_goal"], **pending)


@bp.get("/api/learn/<track>")
def api_track(track):
    return jsonify(steps=steps_of(track))


@bp.post("/api/learn/save")
def api_save():
    body = request.get_json(force=True)
    task_id = str(body.get("id", ""))
    _task(task_id)
    for key, path, value in (("done", build.CHECKS, bool(body.get("done"))), ("answer", ANSWERS, str(body.get("answer", ""))[:20000])):
        if key in body:
            saved = build._read_json(path, {})
            saved[task_id] = value
            build._write_json(path, saved)
    return jsonify(ok=True)


@bp.post("/api/learn/reset")
def api_reset():
    """Start one lesson step from scratch: untick its tasks and clear the answers you typed for it."""
    step_id = str(request.get_json(force=True).get("step", ""))
    ids = [t["id"] for track in TRACKS for s in steps_of(track) if s["id"] == step_id for t in s["tasks"]]
    if not ids:
        abort(404, description="Unknown step.")
    for path in (build.CHECKS, ANSWERS):
        build._write_json(path, {k: v for k, v in build._read_json(path, {}).items() if k not in ids})
    return jsonify(ok=True)


@bp.get("/api/learn/file")
def api_file():
    _, task = _task(request.args.get("id", ""), "file")
    path = C.CLUSTER / "data" / task["path"]
    if not path.is_file():
        return jsonify(error="That file does not exist yet. Do the Run task above first.")
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines()[:40]:
        try:
            lines.append(json.dumps(json.loads(line), indent=2))
        except ValueError:
            lines.append(line)
    return jsonify(name=task["path"], text="\n\n".join(lines)[:20000])


def _spark(script, master, *args, workers=False):
    """Run one of this repo's scripts in the Spark container. -> {ok, output} or {error}. The script and args come from the server, never the browser."""
    if not _running.acquire(blocking=False):
        return {"error": "Another exercise is still running. Wait for it to finish."}
    try:
        nodes = ["spark-master"] + (["spark-worker-1", "spark-worker-2", "spark-worker-3"] if workers else [])
        for command, limit in ((["docker", "compose", "up", "-d", *nodes], 600),
                               (["docker", "compose", "exec", "-T", "spark-master", "/opt/spark/bin/spark-submit", "--master", master,
                                 "--conf", "spark.driver.host=spark-master", script, *args], 900)):
            result = subprocess.run(command, cwd=C.CLUSTER, capture_output=True, encoding="utf-8", errors="replace", timeout=limit)
            if result.returncode:
                break
    except FileNotFoundError:
        return {"error": "Docker was not found. Start Docker Desktop, then try again."}
    except subprocess.TimeoutExpired:
        return {"error": "That took too long and was stopped. Check that Docker Desktop is healthy."}
    finally:
        _running.release()
    output = "\n".join(l for l in (result.stdout + result.stderr).splitlines() if not NOISE.search(l)).strip()
    log.info("lesson run %s %s -> exit %s", script.rsplit("/", 1)[-1], " ".join(args), result.returncode)
    return {"ok": result.returncode == 0, "output": output[-30000:]}


@bp.post("/api/learn/run")
def api_run():
    track, task = _task(str(request.get_json(force=True).get("id", "")), "run")
    if track == "delta":
        return jsonify(_spark(f"/opt/work/{task['script']}", "spark://spark-master:7077", workers=True))
    return jsonify(_spark(f"/opt/spark_mastery/labs/{task['script']}", "local[2]"))


# ---------------------------------------------------------------- watch a table change, one operation at a time
def _history():
    return build._read_json(C.CLUSTER / "data" / "walk" / "history.json", [])


def _schema():
    """[{name, type, nullable}] from the metaData entry Delta wrote in the log when the table was created."""
    try:
        for line in (C.CLUSTER / "data" / "walk" / "customers" / "_delta_log" / f"{0:020d}.json").read_text(encoding="utf-8").splitlines():
            entry = json.loads(line)
            if "metaData" in entry:
                return json.loads(entry["metaData"]["schemaString"])["fields"]
    except (OSError, ValueError, KeyError):
        pass
    return []


def _log_files():
    """The real file names in the practice table's _delta_log folder (the hidden .crc checksum files are left out)."""
    folder = C.CLUSTER / "data" / "walk" / "customers" / "_delta_log"
    return sorted(p.name for p in folder.glob("*") if p.is_file() and not p.name.startswith(".")) if folder.is_dir() else []


@bp.get("/walk")
def walk():
    return _page("walk")


@bp.get("/api/learn/walk")
def api_walk():
    return jsonify(history=_history(), schema=_schema(), log_files=_log_files())


@bp.post("/api/learn/walk")
def api_walk_step():
    step = request.get_json(force=True).get("step")
    if step not in range(1, 10):
        abort(404, description="Unknown step.")
    result = _spark("/opt/work/walk.py", "local[2]", str(step))
    return jsonify({**result, "history": _history(), "schema": _schema(), "log_files": _log_files()})


@bp.post("/api/learn/walk/reset")
def api_walk_reset():
    """Delete the practice table and its history. Only ever removes data/walk, which the walkthrough itself creates."""
    if not _running.acquire(blocking=False):
        return jsonify(error="A step is still running. Wait for it to finish.")
    try:
        shutil.rmtree(C.CLUSTER / "data" / "walk", ignore_errors=True)
    finally:
        _running.release()
    left = _history()
    return jsonify(history=left, schema=_schema(), log_files=_log_files(), error="Could not delete the practice folder. Close anything that has it open." if left else "")
