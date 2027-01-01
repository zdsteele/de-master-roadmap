"""Progress dashboard + DSA practice page.   python dashboard/app.py   (from the project root)   ->  http://127.0.0.1:5055

    config.py    paths and tunable constants          problems.py   the problem catalog and problem-source helpers
    store.py     SQLite data layer (runs, ratings,     metrics.py    per-problem facts and the dashboard's totals
                 flags, pins, attempts, backups)
    runner.py    Run, Save + Refresh buttons          applog.py     the app's own event log (shown at /logs)
                                                        app.py        this file: HTTP routes only

Everything is derived from your real code and the run log that the test harnesses append to on every run; nothing is hand-kept or estimated.
The only thing here that edits a 01_dsa/*.py file is the practice page's Save button, and only when you click it (the old code is backed up first).
"""
import logging
import os
import runpy
import secrets
import time

from flask import Flask, abort, jsonify, render_template, request
from werkzeug.exceptions import HTTPException

import applog
import books
import capstone
import build
import config as C
import kafka_lab
import learn
import metrics
import playground
import problems
import resources
import runner
import services
import sqlref
import store

applog.setup()
log = logging.getLogger("dash.app")
app = Flask(__name__)
RELOAD = os.environ.get("DASH_NO_RELOAD") != "1"       # set DASH_NO_RELOAD=1 to run without auto-reload
app.config.update(TEMPLATES_AUTO_RELOAD=True, SEND_FILE_MAX_AGE_DEFAULT=0)      # edited templates/css show up on a plain refresh
TOKEN = secrets.token_urlsafe(16)                      # embedded in the page; POSTs without it are refused
ALLOWED_HOSTS = {f"127.0.0.1:{C.PORT}", f"localhost:{C.PORT}"}


@app.before_request
def _guard():
    """The Run button executes code on this machine, so only this page may talk to the server: the Host check stops DNS-rebinding from other
    sites, and the token (only readable by pages served from here) stops other tabs from POSTing."""
    if request.host not in ALLOWED_HOSTS:
        log.warning("blocked %s %s: unexpected Host %r", request.method, request.path, request.host)
        abort(403)
    if request.method == "POST" and request.headers.get("X-Dash-Token") != TOKEN:
        log.warning("blocked POST %s: missing or wrong token", request.path)
        abort(403)
    request.environ["dash.token"] = TOKEN


app.register_blueprint(books.bp)
app.register_blueprint(build.bp)
app.register_blueprint(capstone.bp)
app.register_blueprint(kafka_lab.bp)
app.register_blueprint(learn.bp)
app.register_blueprint(playground.bp)
app.register_blueprint(resources.bp)
app.register_blueprint(services.bp)
app.register_blueprint(sqlref.bp)

# your own pages in dashboard/local_pages/ (not in git): each .py file there with a `bp` is added
for _page in sorted((C.ROOT / "dashboard" / "local_pages").glob("*.py")):
    _module = runpy.run_path(str(_page))
    app.register_blueprint(_module["bp"])


def _problem(key):
    it = problems.find(key)
    if not it:
        abort(404, description="Not a runnable problem.")
    return it


@app.errorhandler(404)
def _not_found(e):
    return jsonify(error=e.description), 404


@app.errorhandler(Exception)
def _crash(e):
    if isinstance(e, HTTPException):
        return e
    log.exception("unhandled error on %s %s", request.method, request.path)
    return jsonify(error="Something went wrong inside the dashboard. The details are on the Logs page."), 500


# ---------------------------------------------------------------- dashboard
@app.get("/code")
def index():
    return render_template("index.html", profile=C.PROFILE, token=TOKEN)


@app.get("/api/stats")
def api_stats():
    return jsonify(metrics.stats())


@app.post("/api/refresh")
def api_refresh():
    spark = request.args.get("spark") == "1"
    note = runner.refresh(spark=spark)
    log.info("refresh%s: %s", " (+PySpark)" if spark else "", note or "ok")
    return jsonify({**metrics.stats(), "note": note})


@app.post("/api/mark")
def api_mark():
    """Record how a problem went. Send `key` plus any of: `rating` (0 clears; 1 peeked, 2 hint, 3 alone, 4 easy for me), `hard` (bool), `note` (str), `mastered` (bool: no more reviews), `liked` (bool: the favorites star),
    `dismiss_pin` (true: stop counting its '# @review' comment; the comment itself stays in your file)."""
    body = request.get_json(force=True)
    key = str(body.get("key", ""))
    if key not in {it["key"] for it in problems.catalog()}:
        return jsonify(error="unknown problem"), 400
    log.info("mark %s: %s", key, ", ".join(f"{k}={repr(body[k])[:60]}" for k in ("rating", "hard", "note", "mastered", "liked", "dismiss_pin") if k in body))
    if "rating" in body:
        if body["rating"] not in (0, 1, 2, 3, 4):
            return jsonify(error="rating must be 0-4"), 400
        store.set_rating(key, body["rating"])
    if "hard" in body or "note" in body:
        store.set_flag(key, body.get("hard"), body.get("note"))
    if "mastered" in body:
        store.set_mastered(key, bool(body["mastered"]))
    if "liked" in body:
        store.set_liked(key, bool(body["liked"]))
    if body.get("dismiss_pin"):
        store.dismiss_pin(key)
    return jsonify(metrics.stats())


# ---------------------------------------------------------------- logs
@app.get("/logs")
def logs_page():
    return render_template("logs.html")


@app.get("/api/logs")
def api_logs():
    """`kind=app` (the dashboard's own events, filter with `level`) or `kind=runs` (every test run); `q` filters by text, `limit` caps the rows."""
    q, limit = request.args.get("q", "")[:100], min(max(request.args.get("limit", 300, type=int), 1), 1000)
    rows = store.recent_runs(q, limit) if request.args.get("kind") == "runs" else store.app_log(request.args.get("level", "INFO"), q, limit)
    return jsonify(rows=rows)


# ---------------------------------------------------------------- practice page (DSA, PySpark and SQL problems)
@app.get("/api/problem")
def api_problem():
    it = _problem(request.args.get("key", ""))
    view = problems.detail(it)         # statement, `source` = your code in the file (shown only on request), `stub` = what the editor starts with
    if view is None:
        abort(404, description=f"Could not find {it['func']} in {it['file']}.")
    return jsonify({**{k: it[k] for k in ("key", "kind", "name", "title", "lc", "diff", "set", "file", "func", "link", "de_rank", "de_tier", "de_total")}, **view, "meta": metrics.practice_state(it)})


@app.get("/api/attempt")
def api_attempt():
    code = store.read_attempt(_problem(request.args.get("key", "")), request.args.get("id", ""))
    if code is None:
        abort(404, description="No such attempt.")
    return jsonify(code=code)


@app.post("/api/run")
def api_run():
    body = request.get_json(force=True)
    it = _problem(str(body.get("key", "")))
    started = time.time()
    result = runner.run_attempt(it, str(body.get("source", "")))
    problem = result["output"].splitlines()[0] if result["status"] == "ERROR" and result["output"] else ""
    log.info("run %s -> %s (%.1fs)%s", it["key"], result["status"], time.time() - started, f": {problem}" if problem else "")
    return jsonify({**result, "meta": metrics.practice_state(it), "stats": metrics.stats()})


@app.post("/api/exec")
def api_exec():
    """The Run code button: run the editor's code and show what it prints (SQL: the rows it returns). No tests, nothing recorded."""
    body = request.get_json(force=True)
    it = _problem(str(body.get("key", "")))
    result = runner.run_code(it, str(body.get("source", "")))
    log.info("run code %s -> %s", it["key"], result["status"])
    return jsonify(result)


@app.post("/api/complexity")
def api_complexity():
    """The Complexity button: measure the editor's code on growing inputs. -> {error} or {time, space, label, sizes, ...} (see complexity.analyse)."""
    body = request.get_json(force=True)
    it = _problem(str(body.get("key", "")))
    started = time.time()
    try:
        result = runner.measure_complexity(it, str(body.get("source", "")))
    except runner.BadCode as e:
        result = {"error": f"{e}\n\nNothing was measured."}
    log.info("complexity %s -> %s (%.1fs)", it["key"], result.get("error", "").splitlines()[0][:80] if result.get("error") else
             f"time {(result['time']['fit'] or {}).get('name')}, space {(result['space']['fit'] or {}).get('name')}", time.time() - started)
    return jsonify(result)


@app.post("/api/save")
def api_save():
    """The Save button (after the page's confirm): write the editor's code into the problem's file."""
    body = request.get_json(force=True)
    it = _problem(str(body.get("key", "")))
    try:
        saved = runner.save_solution(it, str(body.get("source", "")), str(body.get("base", "")))
    except (runner.Conflict, runner.BadCode) as e:
        log.warning("save %s refused: %s", it["key"], str(e).splitlines()[0])
        return jsonify(error=str(e)), 409 if isinstance(e, runner.Conflict) else 400
    log.info("saved %s into %s", it["key"], problems.path_of(it).name)
    return jsonify({**saved, "meta": metrics.practice_state(it), "stats": metrics.stats()})


if __name__ == "__main__":
    # Auto-reload: save any dashboard file (.py, template, css) and the server restarts itself; just refresh the page. The reloader starts a child
    # process that does the real work, so only that one logs. The in-browser debugger stays OFF on purpose: it lets anyone who can reach
    # the port run Python on this machine, and this app already runs your code.
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true" or not RELOAD:
        log.info("starting on http://127.0.0.1:%s", C.PORT)
    app.run(host="127.0.0.1", port=C.PORT, debug=False, use_reloader=RELOAD, use_debugger=False)        # localhost only
