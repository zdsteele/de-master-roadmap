"""Measures how a solution's running time and memory grow with the input size.   python bench.py <problem file> <function name>

Prints ONE JSON object on stdout (the dashboard reads it and fits the curves, see dashboard/complexity.py):
  {"label": ..., "sizes": [n, ...], "time": [seconds per call, ...], "space": [{n, aux, held}, ...], "stopped": why the sizes stopped growing, "error": ...}

Time: for each size n (doubling) the function runs on a fresh copy of the same input, several times; the FASTEST run counts (noise only ever makes a run
slower). Fast calls are batched so each sample lasts long enough for the clock to be accurate.
Space: tracemalloc, per size. `held` = what is still allocated after the call returns (the returned value, plus anything left behind);
`aux` = the peak minus `held`, i.e. the EXTRA memory used while working, with the answer itself not counted.
"""
import contextlib
import copy
import gc
import importlib.util
import json
import os
import random
import sys
import time
import tracemalloc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bench_specs import SPECS, fixed                       # noqa: E402

CALL_LIMIT = 0.4            # stop growing n once one call takes longer than this (seconds)
TIME_BUDGET = 30            # seconds for all the timing
SPACE_BUDGET = 25           # seconds for all the memory measuring
SAMPLE = 0.02               # each timing sample lasts at least this long (seconds)
REPEATS = 5                 # samples per size; the fastest wins


def load(path, func):
    spec = importlib.util.spec_from_file_location("problem_under_test", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, func)


def sizes(s):
    out, n = [], s.n0
    while n <= s.nmax:
        out.append(n)
        n *= 2
    return out


def best_time(fn, args):
    """-> (seconds per call, the first call's duration)."""
    a = copy.deepcopy(args)
    t0 = time.perf_counter()
    fn(*a)
    probe = time.perf_counter() - t0
    reps = max(1, min(2000, int(SAMPLE / max(probe, 1e-7))))
    best = float("inf")
    for _ in range(REPEATS if probe * reps < 0.3 else 3):
        batch = [copy.deepcopy(args) for _ in range(reps)]
        gc.collect()
        gc.disable()
        try:
            t0 = time.perf_counter()
            for a in batch:
                fn(*a)
            best = min(best, (time.perf_counter() - t0) / reps)
        finally:
            gc.enable()
    return best, probe


def memory(fn, args):
    """-> (aux bytes, held bytes) for one call."""
    gc.collect()
    tracemalloc.start()
    try:
        a = copy.deepcopy(args)
        base = tracemalloc.get_traced_memory()[0]
        tracemalloc.reset_peak()
        result = fn(*a)                                    # keep the answer alive: it is what `held` counts
        cur, peak = tracemalloc.get_traced_memory()
        del result
    finally:
        tracemalloc.stop()
    held = max(0, cur - base)
    return max(0, peak - base - held), held


def main(path, func):
    out = {"label": "", "sizes": [], "time": [], "space": [], "stopped": "", "error": ""}
    s = SPECS.get(func)
    if s is None:
        out["error"] = "no-spec"
        return out
    if isinstance(s, fixed):
        out["error"] = "fixed: " + s.why
        return out
    out.update(label=s.label, note=s.note, target={"time": s.time, "space": s.space})
    try:
        fn = load(path, func)
    except Exception as e:
        out["error"] = f"Could not load your code: {type(e).__name__}: {e}"
        return out
    quiet = open(os.devnull, "w")
    t_start, last_n = time.time(), None
    with contextlib.redirect_stdout(quiet):                # your print()s would only slow the measurements down
        for n in sizes(s):
            if time.time() - t_start > TIME_BUDGET:
                out["stopped"] = f"Time budget ({TIME_BUDGET}s) used up at n={last_n}"
                break
            args = s.gen(n, random.Random(n))
            try:
                t, probe = best_time(fn, args)
            except NotImplementedError:
                out["error"] = "not-implemented"
                return out
            except BaseException as e:                     # RecursionError, IndexError on a big input, ...
                out["stopped"] = f"Your code raised {type(e).__name__} at n={n}" + (f": {e}" if str(e) and len(str(e)) < 120 else "")
                if not out["sizes"]:
                    out["error"] = out["stopped"]
                break
            out["sizes"].append(n)
            out["time"].append(t)
            last_n = n
            if probe > CALL_LIMIT:
                out["stopped"] = f"One call took {probe:.2f}s at n={n}, so the sizes stop here"
                break
        else:
            out["stopped"] = f"Reached the largest size ({s.nmax}) without slowing down"
        if out["error"]:
            return out
        m_start = time.time()
        for n, t in zip(out["sizes"], out["time"]):        # memory is measured at the sizes that were fast enough (tracemalloc slows code ~5x)
            if t > CALL_LIMIT / 3 or time.time() - m_start > SPACE_BUDGET:
                break
            try:
                aux, held = memory(fn, s.gen(n, random.Random(n)))
            except BaseException:
                break
            out["space"].append({"n": n, "aux": aux, "held": held})
    return out


if __name__ == "__main__":
    try:
        result = main(sys.argv[1], sys.argv[2])
    except BaseException as e:                             # never leave the dashboard with nothing to read
        result = {"error": f"bench crashed: {type(e).__name__}: {e}", "sizes": [], "time": [], "space": []}
    sys.stdout.write("\n@@BENCH@@" + json.dumps(result))      # the marker lets the dashboard ignore anything your file prints while loading
