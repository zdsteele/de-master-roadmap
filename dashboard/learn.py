"""Start here + guided lessons: one step at a time, with the book page, a Run button and questions."""
import contextlib
import json
import logging
import os
import re
import shutil
import subprocess
import threading
import time
import uuid

from flask import Blueprint, abort, jsonify, redirect, render_template, request, send_file

import build
import config as C
import metrics
import problems

bp = Blueprint("learn", __name__)
log = logging.getLogger("dash.learn")

PICTURES = C.ROOT / "05_lakehouse" / "pictures.json"
SPARK_SHOTS = PICTURES.with_name("spark_ui.json")
BOOK = C.ROOT / "books" / "delta_lake_definitive_guide" / "book.pdf"
BOOK_URL = "https://www.databricks.com/sites/default/files/2024-11/delta-lake-the-definitive-guide-by-o-reilly.pdf"
SPARK = C.ROOT / "04_spark_mastery"
SPARK_BOOK = "/books/spark_definitive_guide"        # books.py serves it
ANSWERS = C.PROGRESS / "answers.json"
TRACKS = {"delta": "Delta Lake", "sql": "SQL", "model": "Data modeling", "spark": "Spark deep dive", "tuning": "Spark tuning", "multimodal": "Multimodal AI (planned)", "capstone": "Capstone project"}
NOISE = re.compile(r" (INFO|WARN) |^WARNING|log4j|SLF4J|^Setting default|^Using Spark|^To adjust logging|^\[Stage")
WALK = os.environ.get("DASH_WALK_DIR", "walk")        # the practice table's folder under data/ (tests use another one)
EVENTS = C.CLUSTER / "data" / "spark-events"       # what the history server reads
_running = threading.Lock()       # one Spark job at a time: they share port 4040 and the practice data folder


LOOK = {'01': 'Jobs tab: click the job. Count the stages and the tasks in each.', '02': 'Executors tab: find the memory column and see how little each process has.', '03': 'Stages tab: compare the number of tasks, and the Shuffle Read and Shuffle Write columns.', '04': "SQL / DataFrame tab: click a query and read the boxes from top to bottom. 'Exchange' means a shuffle.", '05': 'SQL / DataFrame tab: find the join box. Its name tells you the join type (BroadcastHashJoin or SortMergeJoin).', '06': 'Stages tab: open the slowest stage. In Summary Metrics compare the Median and Max columns.', '07': "Stages tab: look for 'Spill' columns. Storage tab is empty once the run has finished.", '08': 'SQL / DataFrame tab: a box named BatchEvalPython is rows visiting Python.', '09': "SQL / DataFrame tab: click a query and find 'number of files read' on the scan box.", '10': 'SQL / DataFrame tab: each micro-batch of the stream is its own query.', '19': 'Jobs tab: one job per action. Open one and look at its stages.', '20': 'Stages tab: compare the Shuffle Write column for groupByKey and reduceByKey.', '21': 'SQL / DataFrame tab: click the join query and find BroadcastHashJoin.', '27': 'SQL / DataFrame tab: each micro-batch of the stream is its own query.'}


LAB_TAB = {'01': 'jobs/', '02': 'executors/', '03': 'stages/', '04': 'SQL/', '05': 'SQL/', '06': 'stages/', '07': 'stages/', '08': 'SQL/', '09': 'SQL/', '10': 'SQL/', '19': 'jobs/', '20': 'stages/', '21': 'SQL/', '27': 'SQL/'}


def _spark_steps():
    """Lessons in the order of the book (04_spark_mastery/book.json), each starting with its pages. A lesson's number is only its name."""
    steps = []
    files = {p.name[:2]: p for p in SPARK.glob("[0-9]*.md")}
    for entry in build._read_json(SPARK / "book.json", []):
        number = entry["n"]
        text = files[number].read_text(encoding="utf-8")
        lab = next(iter(sorted((SPARK / "labs").glob(f"lab{number}_*.py"))), None)
        # Each file has "## Lab" (what you will see) and "## Questions". Shown in the lesson they would give the answer away before your guess,
        # so each goes to the task where you need it. The terminal command in the lab text is for GitHub readers: here it is a button.
        body, sections = text.partition("\n")[2], {}
        for name in ("Lab", "Questions", "Answers"):
            found = re.search(rf"^## {name}\n(.*?)(?=^## |\Z)", body, re.M | re.S)
            if found:
                sections[name], body = found[1].strip(), body[:found.start()] + body[found.end():]
        seen = re.sub(r"`\./run\.ps1 \d+[^`]*`\. ", "", sections.get("Lab", ""))
        tasks = [{"type": "lesson", "text": "Read the lesson below.", "body": body}]
        if lab:
            tasks += [{"type": "answer", "text": "Before running anything: what do you think the lab will print?"},
                      {"type": "run", "script": lab.name, "text": "Click Run, then compare with your guess.", "seen": seen, "look": LOOK.get(number, ""), "tab": LAB_TAB.get(number, "stages/")}]
        asked = sections.get("Questions", "")
        tasks.append({"type": "answer", "text": "Answer these without looking back. Then ask Claude to check them." if asked else
                      "Write down, without looking back, how you would do this yourself. Then ask Claude to check it.", "questions": asked})
        if "Answers" in sections:
            tasks[-1]["answer"] = sections["Answers"]
        for k, task in enumerate(tasks, 1):
            task["id"] = f"spark-{number}:{k}"                  # fixed before the reading is added, so old ticks stay put
        tasks.insert(0, {"id": f"spark-{number}:read", "type": "read", "url": SPARK_BOOK, "page": entry["page"], "text": entry["read"]})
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


def _ui_links():
    return build._read_json(C.PROGRESS / "spark_ui.json", {})


def _remember_ui(key, result):
    """Keep the Spark UI link of a run, so it is still on the page after a refresh."""
    if result.get("ui"):
        build._write_json(C.PROGRESS / "spark_ui.json", {**_ui_links(), key: result["ui"][-1]})


def _tuning_results():
    return build._read_json(C.CLUSTER / "data" / "tuning" / "results.json", {})


def _tuning_steps():
    steps, results = build._read_json(C.ROOT / "05_lakehouse" / "tuning.json", []), _tuning_results()
    for step in steps:
        for task in step["tasks"]:
            if task["type"] == "tune":
                task["results"] = results.get(task["case"], {})
    return steps


def steps_of(track):
    """A track's steps, each task tagged with a stable id and your saved tick and answer."""
    if track not in TRACKS:
        abort(404, description="Unknown track.")
    steps = {"delta": lambda: build._read_json(build.PATH, []), "spark": _spark_steps, "sql": _sql_steps, "model": _model_steps, "tuning": _tuning_steps,
             "multimodal": lambda: build._read_json(C.ROOT / "09_multimodal_ai" / "plan.json", []),
             "capstone": lambda: build._read_json(C.ROOT / "capstone.json", [])}[track]()
    done, answers = build._read_json(build.CHECKS, {}), build._read_json(ANSWERS, {})
    goals = build._read_json(C.ROOT / "05_lakehouse" / "goals.json", {})      # "what this lesson teaches", shown at the top
    pictures = build._read_json(PICTURES, {})                                 # the animated pictures of each lesson
    shots = build._read_json(SPARK_SHOTS, {})                                 # annotated Spark UI screenshots
    for step in steps:
        step["goal"] = goals.get(step["id"])
        step["pictures"] = pictures.get(step["id"], [])
        step["shots"] = shots.get(step["id"], [])
        for n, task in enumerate(step["tasks"], 1):
            task.setdefault("id", f"{step['id']}:{n}")                   # a task may name its own id, so ticks survive a reshuffle
            task["done"] = done.get(task["id"], task.get("passed", False))
            task["mine"] = answers.get(task["id"], "")
            if task["type"] == "tune":
                task["ui"] = {o["id"]: _ui_links().get(f"{task['id']}:{o['id']}", "") for o in task["options"]}
            elif task["type"] == "run":
                task["ui"] = _ui_links().get(task["id"], "")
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
    if track == "capstone":
        return redirect("/capstone")                        # the project has its own workspace page (capstone.py)
    return _page("track", track)


@bp.get("/api/pictures/<key>")
def api_pictures(key):
    return jsonify(build._read_json(PICTURES, {}).get(key, []))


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


@bp.post("/api/learn/tune")
def api_tune():
    body = request.get_json(force=True)
    _, task = _task(str(body.get("id", "")), "tune")
    option = body.get("option")
    if option not in [o["id"] for o in task["options"]]:
        abort(404, description="Unknown option.")
    result = _spark("/opt/work/tuning.py", "spark://spark-master:7077", task["case"], option, workers=True)
    _remember_ui(f"{task['id']}:{option}", result)
    return jsonify({**result, "results": _tuning_results().get(task["case"], {})})


@bp.post("/api/learn/reset")
def api_reset():
    """Start one lesson step from scratch: untick its tasks and clear the answers you typed for it."""
    step_id = str(request.get_json(force=True).get("step", ""))
    ids = [t["id"] for track in TRACKS for s in steps_of(track) if s["id"] == step_id for t in s["tasks"]]
    if not ids:
        abort(404, description="Unknown step.")
    for path in (build.CHECKS, ANSWERS):
        build._write_json(path, {k: v for k, v in build._read_json(path, {}).items() if k not in ids})
    cases = [t["case"] for s in steps_of("tuning") if s["id"] == step_id for t in s["tasks"] if t["type"] == "tune"]
    if cases:
        build._write_json(C.CLUSTER / "data" / "tuning" / "results.json", {k: v for k, v in _tuning_results().items() if k not in cases})
    return jsonify(ok=True)


@bp.get("/api/learn/file")
def api_file():
    _, task = _task(request.args.get("id", ""), "file")
    path = C.CLUSTER / "data" / task["path"].replace("walk/", f"{WALK}/", 1)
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
        nodes = ["spark-master", "spark-history"] + (["spark-worker-1", "spark-worker-2", "spark-worker-3"] if workers else [])
        EVENTS.mkdir(parents=True, exist_ok=True)
        before = set(os.listdir(EVENTS))
        for command, limit in ((["docker", "compose", "up", "-d", *nodes], 600),
                               (["docker", "compose", "exec", "-T", "spark-master", "/opt/spark/bin/spark-submit", "--master", master,
                                 "--conf", "spark.driver.host=spark-master", "--conf", "spark.eventLog.enabled=true",
                                 "--conf", "spark.eventLog.dir=file:/data/spark-events", script, *args], 900)):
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
    apps = sorted(n.replace("eventlog_v2_", "").split(".")[0] for n in set(os.listdir(EVENTS)) - before)
    return {"ok": result.returncode == 0, "output": output[-30000:], "ui": [f"http://localhost:18080/history/{a}/" for a in apps]}


@bp.post("/api/learn/run")
def api_run():
    track, task = _task(str(request.get_json(force=True).get("id", "")), "run")
    if track == "delta":
        result = _spark(f"/opt/work/{task['script']}", "spark://spark-master:7077", workers=True)
    else:
        result = _spark(f"/opt/spark_mastery/labs/{task['script']}", "local[2]")
    _remember_ui(task["id"], result)
    return jsonify(result)


# ---------------------------------------------------------------- watch a table change, one operation at a time
def _history():
    return build._read_json(C.CLUSTER / "data" / WALK / "history.json", [])


def _schema():
    """[{name, type, nullable}] from the metaData entry Delta wrote in the log when the table was created."""
    try:
        for line in (C.CLUSTER / "data" / WALK / "customers" / "_delta_log" / f"{0:020d}.json").read_text(encoding="utf-8").splitlines():
            entry = json.loads(line)
            if "metaData" in entry:
                return json.loads(entry["metaData"]["schemaString"])["fields"]
    except (OSError, ValueError, KeyError):
        pass
    return []


def _walk_code():
    """The real PySpark in walk.py: the block each button runs."""
    text = (C.CLUSTER / "work" / "walk.py").read_text(encoding="utf-8")
    steps = []
    for block in re.findall(r"^(?:el)?if step == \d:\n((?:[ ]{4}.*\n|\n)+)", text[text.index('answer = ""'):], re.M):
        steps.append("\n".join(line[4:] for line in block.rstrip().splitlines()))
    return {"steps": steps}


CONTROL = C.CLUSTER / "data" / "walk_control"


def _compose(*args):
    return subprocess.run(["docker", "compose", *args], cwd=C.CLUSTER, capture_output=True, encoding="utf-8", errors="replace", timeout=600)


def _swap(new, old):
    """os.replace, retried: Windows refuses while the Spark session is reading the old file."""
    for attempt in range(50):
        try:
            return os.replace(new, old)
        except PermissionError:
            if attempt == 49:
                raise
            time.sleep(0.1)


def _walk_step(step):
    """Hand one step to the long-running session (walk_server.py) and wait for it. -> {ok, output} or {error}"""
    if not _running.acquire(blocking=False):
        return {"error": "Another exercise is still running. Wait for it to finish."}
    try:
        CONTROL.mkdir(parents=True, exist_ok=True)
        number = uuid.uuid4().hex
        (CONTROL / "request.tmp").write_text(json.dumps({"id": number, "step": step, "folder": WALK}), encoding="utf-8")
        _swap(CONTROL / "request.tmp", CONTROL / "request.json")
        started = _compose("up", "-d", "spark-walk")
        if started.returncode:
            return {"ok": False, "output": (started.stdout + started.stderr)[-6000:]}
        deadline = time.time() + 180
        while time.time() < deadline:
            answer = build._read_json(CONTROL / "response.json", {})
            if answer.get("id") == number:
                log.info("walk step %s -> ok=%s", step, answer["ok"])
                return {"ok": answer["ok"], "output": "\n".join(l for l in answer["output"].splitlines() if not NOISE.search(l))}
            time.sleep(0.4)
            if time.time() > deadline - 170 and not _compose("ps", "-q", "--status", "running", "spark-walk").stdout.strip():
                break
        return {"ok": False, "output": "The Spark session did not answer.\n" + _compose("logs", "--tail", "30", "spark-walk").stdout[-4000:]}
    except FileNotFoundError:
        return {"error": "Docker was not found. Start Docker Desktop, then try again."}
    except subprocess.TimeoutExpired:
        return {"error": "That took too long and was stopped. Check that Docker Desktop is healthy."}
    finally:
        _running.release()


def _log_files():
    """The real file names in the practice table's _delta_log folder (the hidden .crc checksum files are left out)."""
    folder = C.CLUSTER / "data" / WALK / "customers" / "_delta_log"
    return sorted(p.name for p in folder.glob("*") if p.is_file() and not p.name.startswith(".")) if folder.is_dir() else []


@bp.get("/walk")
def walk():
    return _page("walk")


@bp.get("/api/learn/walk")
def api_walk():
    return jsonify(history=_history(), schema=_schema(), log_files=_log_files(), code=_walk_code())


@bp.post("/api/learn/walk")
def api_walk_step():
    step = request.get_json(force=True).get("step")
    if step not in range(1, 10):
        abort(404, description="Unknown step.")
    result = _walk_step(step)
    return jsonify({**result, "history": _history(), "schema": _schema(), "log_files": _log_files()})


@bp.post("/api/learn/walk/reset")
def api_walk_reset():
    """Delete the practice table and its history. Only ever removes the walkthrough folder, which the walkthrough itself creates."""
    if not _running.acquire(blocking=False):
        return jsonify(error="A step is still running. Wait for it to finish.")
    try:
        shutil.rmtree(C.CLUSTER / "data" / WALK, ignore_errors=True)
        shutil.rmtree(CONTROL, ignore_errors=True)
        with contextlib.suppress(OSError, subprocess.TimeoutExpired):
            _compose("rm", "-sf", "spark-walk")          # a fresh session next time, so the Spark UI starts empty too
    finally:
        _running.release()
    left = _history()
    return jsonify(history=left, schema=_schema(), log_files=_log_files(), error="Could not delete the practice folder. Close anything that has it open." if left else "")
