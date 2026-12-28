"""Turns the run log into per-problem facts (status, first solve, review schedule, struggle signals) and the dashboard's totals.

Only RECORDED facts are used; nothing is inferred from how long an editor was open or how far apart runs were.

  solved          your latest PASS/FAIL result is PASS (TODO rows and Refresh-button runs don't override it)
  first solved    the first time a test run YOU started passed (Refresh runs don't count; if a problem only ever passed during a Refresh
                  it shows 'before tracking' rather than a guessed time)
  fails first     how many of your runs failed before that first pass
  your markers    '# @review [date]' above a problem pulls its review forward and pins it first in Today's queue; '# @hard' = struggled-with.
                  A '# @review' pin ends when you solve the problem after the dashboard first saw it (that PASS counts as a review) or you
                  click "remove flag". The comment itself stays (the dashboard never edits your comments).
  review due      solved cleanly: 7 and 30 days, and Easy ones not at all. Struggled-with problems: 1, 3, 7, 14, 30 days. Only a deliberate single-problem run
                  (terminal or the Run button) on/after the due date counts: PASS moves it up a step, FAIL is a lapse (due again next day,
                  and the problem moves to the short schedule). A PASS later the SAME day as a lapse counts as recovering it: the lapse
                  stays on record, but the review advances instead of repeating.
  daily limit     Today's queue offers at most config.REVIEW_CAP reviews a day; '# @review' pins always show.
  struggled with  any of: you flagged it; rating peeked/hint; you failed a review. (Failing runs alone never count: you may be printing/debugging.)
"""
import datetime as dt
from collections import Counter, defaultdict

import config as C
import priority
import problems
import store


def _parse(ts):
    return dt.datetime.fromisoformat(ts.replace(" ", "T")[:19])


# ---------------------------------------------------------------- one problem
def _marker_date(review):
    """'now' -> today; 'YYYY-MM-DD' -> that date (a typo'd date counts as now); None -> None."""
    if not review:
        return None
    try:
        return dt.date.fromisoformat(review)
    except ValueError:
        return dt.date.today()


def problem_metrics(rows, rating, flagged=False, marks=None, mastered_ts=None, diff=None):
    """rows = chronological log rows for ONE problem (may be empty). marks = the '# @review' / '# @hard' comments above it in your .py file.
    mastered_ts = when you marked it mastered: it then follows the long MASTERED_DAYS schedule counted from that day."""
    marks = marks or {}
    marked_hard = bool(marks.get("hard"))
    flagged = bool(flagged) or marked_hard
    seen = marks.get("seen")                                          # when the dashboard first saw the '# @review' comment
    pin_live = bool(marks.get("review") and seen and not marks.get("dismissed"))
    after_seen = lambda r: pin_live and r["status"] == "PASS" and r.get("mode") == "single" and r["ts"] >= seen   # a deliberate solve since the pin
    real = [r for r in rows if r.get("mode") != "refresh"]            # runs that YOU started
    judged = lambda rs: [r for r in rs if r["status"] in ("PASS", "FAIL")]
    status = (judged(real) or judged(rows) or [{"status": "TODO"}])[-1]["status"]
    first_pass = next((r for r in real if r["status"] == "PASS"), None)
    attempts = [r for r in real if r["status"] in ("FAIL", "PASS")]
    pass_i = next((i for i, r in enumerate(attempts) if r["status"] == "PASS"), None)
    mastered_at = _parse(mastered_ts) if mastered_ts and first_pass else None      # only a problem you have actually passed can be mastered
    struggling = (bool(flagged) or rating in (1, 2)) and not mastered_at

    # review schedule: walk your deliberate single-problem runs after the first pass (after the day you mastered it, if you did)
    due, stage, lapses, lapse_day, reviewed_on = None, 0, 0, None, None
    if first_pass:
        days = lambda: C.MASTERED_DAYS if (mastered_at and not lapses) else C.HARD_DAYS if (struggling or lapses) else C.REVIEW_DAYS
        due = (mastered_at or _parse(first_pass["ts"])) + dt.timedelta(days=days()[0])
        for r in real[real.index(first_pass) + 1:]:
            if due is None:
                break
            if r.get("mode") != "single" or r["status"] not in ("PASS", "FAIL"):
                continue
            t = _parse(r["ts"])
            if mastered_at and t < mastered_at:                      # what happened before you called it mastered is history, not a review
                continue
            if t.date() < due.date() and not (r["status"] == "PASS" and t.date() == lapse_day) and not after_seen(r):   # an early run is practice, not a review
                continue                                             # ...except a PASS on the day you lapsed (recovered in the same sitting) or one after you pinned it
            reviewed_on = t.date()
            if r["status"] == "PASS":
                stage += 1
                due = t + dt.timedelta(days=days()[stage]) if stage < len(days()) else None
            else:                                                    # failed on a due day: lapse -> back to the start, due again tomorrow
                lapses += 1
                stage, due, lapse_day = -1, t + dt.timedelta(days=1), t.date()

    if diff == "Easy" and not struggling and not lapses and not mastered_at:
        due = None                                                   # an easy one you solved cleanly is finished: no reviews

    # a '# @review' comment can only bring the review forward: due = the earlier of the schedule and your marker
    solved_since = any(after_seen(r) for r in real)                   # you solved it after pinning it: the pin has done its job
    pin, pin_date = None, _marker_date(marks.get("review")) if pin_live and not solved_since else None
    if pin_date:
        due = min(due, dt.datetime.combine(pin_date, dt.time())) if due else dt.datetime.combine(pin_date, dt.time())
        if pin_date <= dt.date.today():                            # a future date only moves the due date; the 📌 label appears once it arrives
            pin = "# @review in your file"

    reasons = []
    if mastered_at:
        pass                                                         # mastered: old struggles no longer count (a failed review since then still does)
    elif marked_hard:
        reasons.append("# @hard in your file")
    elif flagged:
        reasons.append("marked hard by you")
    if rating == 1 and not mastered_at:
        reasons.append("peeked at the answer")
    elif rating == 2 and not mastered_at:
        reasons.append("needed a hint")
    if lapses:
        reasons.append(f"failed {lapses} review" + ("s" if lapses > 1 else ""))
    score = 2 * lapses if mastered_at else (3 if flagged else 0) + {1: 2, 2: 1}.get(rating, 0) + 2 * lapses
    return {"status": status, "mastered": bool(mastered_at), "first_pass": first_pass["ts"] if first_pass else None,
            "failed_attempts": pass_i,                                   # your failing runs before the first pass (None until you pass)
            "before_tracking": status == "PASS" and first_pass is None,  # passes, but only ever seen by a Refresh: time unknown
            "review_due": due.date().isoformat() if due else None, "review_done": bool(first_pass and due is None),
            "reviewed_today": reviewed_on == dt.date.today(),
            "pin": pin, "pinned": bool(pin),
            "lapses": lapses, "struggle": reasons, "score": score}


def with_pin(it, pins):
    """The problem's '# @review' / '# @hard' marks plus what the dashboard remembers about the pin (when first seen, dismissed)."""
    marks = dict(it.get("marks") or {})
    return {**marks, **(pins.get(it["key"]) or {})} if marks.get("review") else marks


def practice_state(it):
    """What the practice page shows next to the editor for one problem."""
    key = it["key"]
    rows = store.read_log(it)
    rating = (store.ratings().get(key) or {}).get("rating")
    hard = store.flags().get(key) or {}
    m = problem_metrics(rows, rating, hard.get("flag"), with_pin(it, store.pins()), store.mastered().get(key), it["diff"])
    own = [r for r in rows if r.get("mode") != "refresh"]
    return {"status": m["status"], "rating": rating, "flag": bool(hard.get("flag")), "mastered": m["mastered"], "note": hard.get("note", ""),
            "struggle": m["struggle"], "review_due": m["review_due"], "pin": m["pin"], "attempts": store.list_attempts(it),
            "runs": [{"ts": r["ts"], "status": r["status"], "mode": r.get("mode", "")} for r in reversed(own[-8:])]}


# ---------------------------------------------------------------- whole dashboard
_INTERNAL = ("kind", "marks", "pinned", "lapses", "score", "reviewed_today")        # per-problem facts the page never reads; kept out of the payload


def _tally(items, field):
    t = defaultdict(lambda: [0, 0])
    for it in items:
        t[it[field]][1] += 1
        t[it[field]][0] += it["solved"]
    return t


def _daily(solved, today):
    """Last 30 days: [{date, solved, cumulative}] counted from first-pass dates."""
    per_day = Counter(it["first_pass"][:10] for it in solved)
    days = [(today - dt.timedelta(days=i)).isoformat() for i in range(29, -1, -1)]
    total = sum(1 for it in solved if it["first_pass"][:10] < days[0])
    out = []
    for d in days:
        total += per_day.get(d, 0)
        out.append({"date": d, "solved": per_day.get(d, 0), "cumulative": total})
    return out


def _away_days():
    """Every date inside a config.AWAY window, as ISO strings."""
    out = set()
    for a, b in C.AWAY:
        d, end = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
        while d <= end:
            out.add(d.isoformat())
            d += dt.timedelta(days=1)
    return out


def _streak(solved, today):
    """Consecutive days with a first solve. Days inside config.AWAY are skipped: they neither count nor break the streak."""
    active, away = {it["first_pass"][:10] for it in solved}, _away_days()
    d, n = today, 0
    while True:
        iso = d.isoformat()
        if iso in active:
            n += 1
        elif iso not in away and d != today:      # today may still be unsolved; any other empty, non-away day ends the streak
            break
        d -= dt.timedelta(days=1)
    return n


def _daily_mix(solved, todo, today):
    """Today's goal per kind: [{kind, got, goal}]. A kind with fewer problems left than its goal hands the difference to config.SPILL_TO,
    and solving more than a kind's goal does not make up for another kind (the extras are bonus)."""
    done = Counter(it["kind"] for it in solved if it["first_pass"][:10] == today.isoformat())
    left = Counter(it["kind"] for it in todo)
    goal = {k: min(n, done[k] + left[k]) for k, n in C.DAILY_NEW.items()}
    if C.SPILL_TO in goal:
        goal[C.SPILL_TO] = min(goal[C.SPILL_TO] + sum(n - goal[k] for k, n in C.DAILY_NEW.items()), done[C.SPILL_TO] + left[C.SPILL_TO])
    return [{"kind": k, "got": min(done[k], g), "goal": g} for k, g in goal.items()]


def stats():
    items, log = problems.catalog(), store.read_log()
    ratings, hard, mastered = store.ratings(), store.flags(), store.mastered()
    pins = store.sync_pins([it["key"] for it in items if (it.get("marks") or {}).get("review")])
    by_key = defaultdict(list)
    for r in log:
        by_key[f"{r['file']}::{r['name']}"].append(r)
    for it in items:
        rating = (ratings.get(it["key"]) or {}).get("rating")
        h = hard.get(it["key"]) or {}
        it.update(problem_metrics(by_key.get(it["key"], []), rating, h.get("flag"), with_pin(it, pins), mastered.get(it["key"]), it["diff"]))
        it.update(solved=it["status"] == "PASS", rating=rating, flag=bool(h.get("flag")), note=h.get("note", ""))

    today = dt.date.today()
    solved = sorted((it for it in items if it["first_pass"]), key=lambda it: it["first_pass"])
    due = [it for it in items if it["review_due"] and it["review_due"] <= today.isoformat()]
    todo = sorted((it for it in items if it["runnable"] and it["status"] == "TODO" and it["diff"] not in C.CHALLENGE_DIFFS),     # the notoriously hard ones are not "next up"
                  key=lambda it: priority.rank(it["key"]))                                                                 # most useful for data engineer interviews first (priority.py)
    mix = _daily_mix(solved, todo, today)
    got, goal = sum(m["got"] for m in mix), sum(m["goal"] for m in mix)
    if got < goal:                                                  # what is left of today's goal, per kind, in priority order
        need, new_next = {m["kind"]: m["goal"] - m["got"] for m in mix}, []
        for it in todo:
            if need.get(it["kind"], 0) > 0:
                new_next.append(it)
                need[it["kind"]] -= 1
    else:                                                           # goal reached: a selection of bonus problems
        new_next = todo[:C.BONUS_SHOWN]
    hards = [it for it in items if it["diff"] in C.CHALLENGE_DIFFS]
    core = [it for it in items if it["diff"] not in C.CHALLENGE_DIFFS]                             # the goal that matters most: every easy and medium problem
    challenge = [it for it in hards if it["runnable"] and not it["solved"]]
    by_set, by_diff = _tally(items, "set"), _tally(items, "diff")
    kind = lambda k: [sum(i["solved"] for i in items if i["kind"] == k), sum(1 for i in items if i["kind"] == k)]
    pick = lambda it, *keys: {k: it[k] for k in keys}
    link = ("title", "set", "diff", "key", "runnable")
    reviews = sorted(due, key=lambda it: (not it["pinned"], -it["score"], it["review_due"]))        # your # @review pins first, then struggled-with, then most overdue
    done_today = sum(it["reviewed_today"] for it in items)
    pinned = sum(it["pinned"] for it in reviews)
    shown = reviews[:max(pinned, C.REVIEW_CAP - done_today)]          # pins sort first, so they are always among those shown
    return {
        "total": len(items), "solved": sum(it["solved"] for it in items),
        "dsa": kind("DSA"), "sql": kind("SQL"), "pyspark": kind("PySpark"),
        "failing": sum(it["status"] == "FAIL" for it in items),
        "this_week": sum(1 for it in solved if it["first_pass"][:10] >= (today - dt.timedelta(days=6)).isoformat()),
        "streak": _streak(solved, today), "due_count": len(due),
        "before_tracking": sum(it["before_tracking"] for it in items),
        "by_set": [{"name": s, "solved": v[0], "total": v[1]} for s, v in by_set.items()],           # dicts keep first-seen (catalog) order
        "by_diff": [{"name": d, "solved": by_diff[d][0], "total": by_diff[d][1]} for d in ("Easy", "Medium", "Hard") if d in by_diff],
        "daily": _daily(solved, today),
        "hours": [Counter(_parse(it["first_pass"]).hour for it in solved).get(h, 0) for h in range(24)],
        "recent": [pick(it, *link, "first_pass", "failed_attempts") for it in reversed(solved[-10:])],
        "queue": {"reviews": [pick(it, *link, "review_due", "struggle", "pin") for it in shown], "more": len(due) - len(shown),
                  "done_today": done_today, "cap": C.REVIEW_CAP,
                  "new": [pick(it, *link) for it in new_next], "new_today": got, "new_goal": goal, "mix": mix},
        "core": [sum(it["solved"] for it in core), len(core)],
        "challenge": {"pool": [pick(it, *link, "status") for it in challenge], "shown": C.CHALLENGE_SHOWN,
                      "solved": sum(it["solved"] for it in hards), "total": len(hards)},
        "struggled": [pick(it, *link, "struggle", "note", "status", "flag") for it in sorted((i for i in items if i["struggle"]), key=lambda i: (-i["score"], i["title"]))],
        "problems": [{k: v for k, v in it.items() if k not in _INTERNAL} for it in items],
        "log_started": log[0]["ts"] if log else None, "last_run": log[-1]["ts"] if log else None,
    }
