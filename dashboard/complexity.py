"""Turns the measurements from 01_dsa/bench.py into a verdict ("O(n log n)") and the curves to draw.

Every candidate class f(n) is fitted as  y ~ a + b*f(n)  (a = fixed overhead, b = cost per unit, both >= 0) by least squares on the RELATIVE error, so a
big n does not drown out a small one. Of the classes that fit about as well as the best one, the SIMPLEST wins (Occam), and the runners-up are reported
as "could also be ...", so a close call is never presented as a certainty.
"""
import math
import re

CLASSES = ["1", "log n", "n", "n log n", "n^2", "n^3", "2^n"]
_F = {"1": lambda n: 1.0, "log n": lambda n: math.log2(n), "n": lambda n: float(n), "n log n": lambda n: n * math.log2(n),
      "n^2": lambda n: float(n) ** 2, "n^3": lambda n: float(n) ** 3, "2^n": lambda n: 2.0 ** n}
PRETTY = {"1": "O(1)", "log n": "O(log n)", "n": "O(n)", "n log n": "O(n log n)", "n^2": "O(n²)", "n^3": "O(n³)", "2^n": "O(2ⁿ)"}
BIG_N_WEIGHT = 0.5                  # >0 counts large n more than small n (small n is mostly fixed overhead)
_ABOVE = (1.6, 0.03)                # ...and a class above that verdict is listed only within best * 1.6 + 0.03
_SAME = (1.25, 0.01)                # a simpler class replaces the best-fitting one when its error is within best * 1.25 + 0.01 (Occam)
_PLAUSIBLE = (2.5, 0.05)            # a class stays "possible" while its error is within best * 2.5 + 0.03: timings can't rule it out


def _fit_one(points, f):
    """Best (a, b >= 0) for y ~ a + b*f(n), weights 1/y^2. -> (rms relative error, a, b)"""
    top = max(n for n, _ in points)
    w = [(n / top) ** BIG_N_WEIGHT / (y * y) for n, y in points]
    fx = [f(n) for n, _ in points]
    ys = [y for _, y in points]
    s_w, s_f, s_ff = sum(w), sum(wi * x for wi, x in zip(w, fx)), sum(wi * x * x for wi, x in zip(w, fx))
    s_y, s_fy = sum(wi * y for wi, y in zip(w, ys)), sum(wi * x * y for wi, x, y in zip(w, fx, ys))
    det = s_w * s_ff - s_f * s_f
    a, b = ((s_ff * s_y - s_f * s_fy) / det, (s_w * s_fy - s_f * s_y) / det) if det > 1e-300 else (s_y / s_w, 0.0)
    if b < 0:
        a, b = s_y / s_w, 0.0
    elif a < 0:
        a, b = 0.0, s_fy / s_ff
    err = math.sqrt(sum(wi * (a + b * x - y) ** 2 for wi, x, y in zip(w, fx, ys)) / len(ys))
    return err, a, b


def _slope(points):
    """log-log slope over the larger half of the sizes (about 0 flat, 1 linear, 2 quadratic), as the MEDIAN of all pairwise slopes so that one noisy
    point cannot swing it. An independent check on the curve fit."""
    pts = points[len(points) // 2:]
    pair = sorted((math.log(y2 / y1)) / math.log(n2 / n1) for i, (n1, y1) in enumerate(pts) for n2, y2 in pts[i + 1:] if n2 > n1)
    return pair[len(pair) // 2] if pair else None


_SLOPE_GAP = 0.4                    # a class is "possible" only if its own growth rate over the measured range is within this of the measured slope

def fit(points, floor=0.0, skip=()):
    """points = [(n, y), ...] -> {cls, also, slope, curve, scores, a, b} or None when there are too few points. `skip` = classes not to consider."""
    pts = [(n, max(y, floor)) for n, y in points if y is not None]
    pts = [(n, y) for n, y in pts if y > 0]
    if len(pts) < 4:
        return None
    classes = [c for c in CLASSES if c not in skip and (c != "2^n" or pts[-1][0] <= 60)]            # 2^n overflows past n ~ 1000; only meaningful for tiny n
    fits = {c: _fit_one(pts, _F[c]) for c in classes}
    best = min(e for e, _, _ in fits.values())
    slope = _slope(pts)
    near = lambda c: slope is None or abs(slope - (_slope([(n, _F[c](n)) for n, _ in pts]) or 0)) <= _SLOPE_GAP
    top = min(classes, key=lambda c: fits[c][0])
    loose = [c for c in classes if c == top or (fits[c][0] <= best * _PLAUSIBLE[0] + _PLAUSIBLE[1] and near(c))]
    cls = next(c for c in loose if fits[c][0] <= best * _SAME[0] + _SAME[1])      # the simplest of those that fits about as well as the best
    # classes ABOVE the verdict need stronger evidence to be listed (otherwise every clean O(n) would say "could also be O(n log n)")
    plausible = [c for c in loose if CLASSES.index(c) <= CLASSES.index(cls) or fits[c][0] <= best * _ABOVE[0] + _ABOVE[1]]
    err, a, b = fits[cls]
    lo, hi = pts[0][0], pts[-1][0]
    curve = [(n, a + b * _F[cls](n)) for n in _log_grid(lo, hi)]
    return {"cls": cls, "name": PRETTY[cls], "possible": plausible, "also": [PRETTY[c] for c in plausible if c != cls], "error": round(err, 4), "slope": slope,
            "a": a, "b": b, "curve": curve, "scores": {c: round(fits[c][0], 4) for c in classes}}


def _log_grid(lo, hi, steps=40):
    return sorted({round(lo * (hi / lo) ** (i / steps)) for i in range(steps + 1)})


def curve_of(cls, points, floor=0.0):
    """The same data fitted ONLY with class `cls` (to draw the target's curve next to the measured one)."""
    pts = [(n, max(y, floor)) for n, y in points if y and y > 0]
    if len(pts) < 4 or cls not in _F:
        return None
    _, a, b = _fit_one(pts, _F[cls])
    return [(n, a + b * _F[cls](n)) for n in _log_grid(pts[0][0], pts[-1][0])]


_LOG_FACTOR = {("n", "n log n"), ("1", "log n")}      # pairs a timing run cannot reliably tell apart (the difference is one log n factor)


def compare(fitted, target):
    """-> 'matches' | 'better' | 'worse' | 'unclear'. 'worse' only when EVERY class the data allows is above the target, 'better' only when every one
    is below; 'unclear' when the data sits one log factor above the target (O(n log n) measured, O(n) wanted), which timing cannot settle."""
    t = CLASSES.index(target)
    ranks = [CLASSES.index(c) for c in fitted["possible"]]
    if t in ranks:
        return "matches"
    if min(ranks) < t:
        return "better"
    return "unclear" if (target, CLASSES[min(ranks)]) in _LOG_FACTOR else "worse"


# ---------------------------------------------------------------- one problem, end to end
_SPACE_FLOOR = 256                             # bytes: below this is measuring noise (interpreter bookkeeping), so smaller readings are shown as 256 B
_SPACE_SKIP = ("n log n", "2^n")                 # memory does not grow like n log n; the allocator's resizing steps only make it look that way


_MEANING = {
    "time": {
        "1": "the work does not depend on the input size: a fixed number of steps (an index, a hash lookup, arithmetic).",
        "log n": "each step throws away a constant fraction of what is left (binary search, a loop that halves or doubles a value).",
        "n": "every element is looked at a constant number of times: one loop over the input (hash lookups inside it cost O(1) each).",
        "n log n": "a pass over all n elements with a log n step each, typically a sort (sorted(), list.sort()) or a divide-and-conquer.",
        "n^2": "for every element the code goes over (nearly) all the others: a loop inside a loop, or something O(n) inside a loop "
               "(`x in some_list`, `list.index`, `list.remove`, `list.insert(0, ...)`, slicing or concatenating a string/list inside the loop).",
        "n^3": "three nested levels of work over the input.",
    },
    "space": {
        "1": "only a fixed number of variables are kept; nothing grows with the input.",
        "log n": "memory grows with something logarithmic, usually the call stack of a recursion that halves the input (or a sort's internal stack).",
        "n": "the code builds something that holds about one item per input element: a set, dict, list, a copy of the input, or a string built piece by piece.",
        "n^2": "a table or a list of lists with about n x n cells.",
        "n^3": "a three-dimensional table.",
    },
}


def _per_doubling(points):
    """How much y multiplies when n doubles, over the larger half of the sizes (median of the pairwise factors)."""
    pts = [(n, y) for n, y in points[len(points) // 2:] if y > 0]
    f = sorted((y2 / y1) ** (math.log(2) / math.log(n2 / n1)) for i, (n1, y1) in enumerate(pts) for n2, y2 in pts[i + 1:] if n2 > n1)
    return f[len(f) // 2] if f else None


def _bytes(b):
    return f"{b:.0f} B" if b < 1024 else f"{b / 1024:.1f} KB" if b < 1 << 20 else f"{b / (1 << 20):.1f} MB"


def _seconds(s):
    return f"{s * 1e9:.0f} ns" if s < 1e-6 else f"{s * 1e6:.1f} µs" if s < 1e-3 else f"{s * 1e3:.1f} ms" if s < 1 else f"{s:.2f} s"


def explain(kind, sec, source=""):
    """Plain-language reason for the verdict: what was measured, and what that growth means in code. It cannot point at a LINE (it only sees the
    measurements); it says what the growth pattern means."""
    fit = sec["fit"]
    if not fit:
        return None
    pts, cls = sec["points"], fit["cls"]
    last_n, last_y = pts[-1]
    g = _per_doubling(pts)
    if kind == "time":
        seen = f"At n = {last_n:,} it took {_seconds(last_y)}."
        if g is not None:
            seen += f" Doubling n multiplied the time by about {g:.2f}x" + {"1": " (1x would be flat).", "log n": " (a little above 1x).", "n": " (2x is linear).",
                    "n log n": " (a bit over 2x).", "n^2": " (4x is quadratic).", "n^3": " (8x is cubic)."}.get(cls, ".")
    else:
        seen = f"At n = {last_n:,} the extra memory was {_bytes(last_y)}"
        seen += f" (about {last_y / last_n:.1f} bytes per element)." if cls not in ("1", "log n") else "."
        if g is not None:
            seen += f" Doubling n multiplied it by about {g:.2f}x" + {"1": " (1x would be flat).", "n": " (2x is linear).", "n^2": " (4x is quadratic)."}.get(cls, ".")
    text = _MEANING[kind].get(cls)
    if cls == "n log n" and "n" in fit["possible"]:        # timing cannot separate these two; say so instead of blaming a sort that may not exist
        sorts = re.search(r"sorted\s*\(|\.sort\s*\(|heapq|bisect|heap(?:ify|push|pop)", source or "")
        text = ("timing cannot tell O(n) from O(n log n) here (the extra 'log' is usually just cache and memory effects on big inputs). "
                + ("Your code calls a sort/heap/bisect, so O(n log n) is real." if sorts else
                   "Your code has no sort, heap or bisect, so the reading to trust is O(n): one pass with O(1) hash lookups."))
        return {"seen": seen, "means": "Read this as: " + text, "per_doubling": g}
    return {"seen": seen, "means": text and f"So it is {PRETTY[cls]}: {text}", "per_doubling": g}


def analyse(raw, source=""):
    """bench.py's JSON -> what the page shows."""
    if raw.get("error"):
        return {"error": raw["error"]}
    out = {"label": raw["label"], "target": raw["target"], "stopped": raw["stopped"], "sizes": raw["sizes"]}
    t_pts = list(zip(raw["sizes"], raw["time"]))
    out["time"] = {"points": t_pts, "fit": fit(t_pts, floor=1e-8)}
    if raw["space"]:
        aux = [(r["n"], max(r["aux"], _SPACE_FLOOR)) for r in raw["space"]]
        held = [(r["n"], max(r["held"], _SPACE_FLOOR)) for r in raw["space"]]
        out["space"] = {"points": aux, "fit": fit(aux, _SPACE_FLOOR, _SPACE_SKIP), "held": fit(held, _SPACE_FLOOR, _SPACE_SKIP), "held_points": held}
    else:
        out["space"] = {"points": [], "fit": None, "held": None, "held_points": []}
    for key in ("time", "space"):
        sec, goal = out[key], raw["target"][key]
        sec["target"], sec["target_name"] = goal, PRETTY[goal]
        sec["target_curve"] = curve_of(goal, sec["points"], 1e-8 if key == "time" else _SPACE_FLOOR)
        sec["verdict"] = compare(sec["fit"], goal) if sec["fit"] else None
        sec["why"] = explain(key, sec, source)
    return out
