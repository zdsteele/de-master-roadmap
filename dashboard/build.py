"""The Build page: lakehouse path, pipeline design prompts, data modeling exercises and the model designer."""
import json
import logging
import re

from flask import Blueprint, abort, jsonify, render_template, request

import config as C
import reviewer

bp = Blueprint("build", __name__)
log = logging.getLogger("dash.build")

PROMPTS = C.ROOT / "08_system_design" / "prompts"
EXERCISES = C.ROOT / "07_data_modeling" / "exercises"
PATH = C.ROOT / "05_lakehouse" / "path.json"
CHECKS = C.PROGRESS / "checklist.json"
DESIGNS = C.PROGRESS / "designs"


def _read_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=1), encoding="utf-8")


def _documents(folder, prefix):
    """Each markdown file: '# title', the question, then '## Model answer'."""
    items = []
    for path in sorted(folder.glob("*.md")):
        head, _, answer = path.read_text(encoding="utf-8").partition("## Model answer")
        title, _, question = head.strip().partition("\n")
        items.append({"id": f"{prefix}-{path.stem}", "title": title.lstrip("# ").strip(), "question": question.strip(), "answer": answer.strip()})
    return items


def content():
    done = _read_json(CHECKS, {})
    groups = {"lakehouse": _read_json(PATH, []), "prompts": _documents(PROMPTS, "design"), "exercises": _documents(EXERCISES, "model")}
    for items in groups.values():
        for item in items:
            item["done"] = done.get(item["id"], False)
    return groups


@bp.get("/build")
def page():
    return render_template("build.html", token=request.environ["dash.token"], profile=C.PROFILE)


@bp.get("/api/build")
def api_build():
    return jsonify({**content(), "has_key": reviewer.has_credentials()})


@bp.post("/api/build/check")
def api_check():
    body = request.get_json(force=True)
    known = {item["id"] for items in content().values() for item in items}
    if body.get("id") not in known:
        abort(404, description="Unknown item.")
    done = _read_json(CHECKS, {})
    done[body["id"]] = bool(body.get("done"))
    _write_json(CHECKS, done)
    return jsonify(ok=True)


def _design_file(name):
    if not re.fullmatch(r"[a-z0-9_-]{1,64}", name or ""):
        abort(404, description="Unknown design.")
    return DESIGNS / f"{name}.json"


@bp.get("/api/build/design/<name>")
def api_design(name):
    return jsonify(_read_json(_design_file(name), {"tables": [], "notes": "", "review": None}))


@bp.post("/api/build/design/<name>")
def api_save_design(name):
    body = request.get_json(force=True)
    _write_json(_design_file(name), {"tables": body.get("tables", []), "notes": body.get("notes", ""), "review": body.get("review")})
    return jsonify(ok=True)


@bp.post("/api/build/key")
def api_key():
    reviewer.save_key(str(request.get_json(force=True).get("key", "")))
    log.info("Anthropic API key %s", "saved" if reviewer.saved_key() else "removed")      # never log the key itself
    return jsonify(has_key=reviewer.has_credentials())


def _review_inputs():
    body = request.get_json(force=True)
    tables = body.get("tables") or []
    if not tables:
        abort(404, description="Add at least one table first.")
    exercise = next((e for e in content()["exercises"] if e["id"] == body.get("exercise")), None)
    design = {"tables": [{k: v for k, v in t.items() if k not in ("x", "y")} for t in tables], "notes": str(body.get("notes", ""))[:5000]}
    if len(json.dumps(design)) > 60_000:
        abort(404, description="This design is too large to review.")
    return (exercise["question"], exercise["answer"], design) if exercise else ("", "", design)


@bp.post("/api/build/review")
def api_review():
    try:
        result = reviewer.review(*_review_inputs())
    except reviewer.ReviewError as error:
        return jsonify(error=str(error))
    log.info("model review: %s (%s/10)", result["verdict"], result["score"])
    return jsonify(review=result)


@bp.post("/api/build/prompt")
def api_prompt():
    exercise, reference, design = _review_inputs()
    return jsonify(prompt=f"{reviewer.SYSTEM}\n\nGive a verdict, a score out of 10, strengths, problems with fixes, and the next step.\n\n"
                          f"{reviewer.prompt_for(exercise, reference, design)}")
