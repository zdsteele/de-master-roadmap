"""Test harness for the PySpark problems (runs INSIDE the Spark container via run.ps1 / run.sh).

Each problem is a function that takes DataFrames (and maybe plain args) and returns a DataFrame.
A case = input tables + the exact expected output (column names AND rows). Row order is ignored unless ordered=True.
A stub that still raises NotImplementedError shows as TODO.
Results are appended to .progress/log.jsonl (same format as 01_dsa) so the dashboard can track them.
"""
import copy  # noqa: F401
import datetime
import decimal
import json
import os
import sys
import traceback

from pyspark.sql import SparkSession


def get_spark():
    return (SparkSession.builder.appName("pyspark_practice")
            .config("spark.sql.shuffle.partitions", "4")
            .config("spark.sql.session.timeZone", "UTC")
            .config("spark.ui.showConsoleProgress", "false")
            .getOrCreate())


class P:
    """name, fn, cases (list of case dicts) or check=callable(spark, fn) -> (ok, message) for plan/behaviour tests."""
    def __init__(self, name, fn, cases=None, check=None):
        self.name, self.fn, self.cases, self.check = name, fn, cases or [], check


def case(inputs, expected, ordered=False, args=()):
    """inputs   = [(ddl_schema, [rows...]), ...]   -> becomes the DataFrames passed to your function, in order
       expected = (column_names, [rows...])         -> your result must have EXACTLY these columns (same order) and rows
       args     = extra plain arguments passed after the DataFrames (e.g. n, gap_minutes)"""
    return {"inputs": inputs, "expected": expected, "ordered": ordered, "args": args}


def _norm(v):
    if isinstance(v, float):
        return round(v, 4)
    if isinstance(v, decimal.Decimal):
        return round(float(v), 4)
    if isinstance(v, dict):
        return tuple(sorted((str(k), _norm(x)) for k, x in v.items()))
    if isinstance(v, (list, tuple)):
        return tuple(_norm(x) for x in v)
    return v


def _rows(rows):
    return [tuple(_norm(v) for v in r) for r in rows]


def _key(t):
    return repr(t)


def run_case(spark, fn, c):
    dfs = [spark.createDataFrame(rows, ddl) for ddl, rows in c["inputs"]]
    out = fn(*dfs, *c["args"])
    if out is None:
        return False, "your function returned None - return a DataFrame"
    cols, exp = c["expected"]
    if list(out.columns) != list(cols):
        return False, f"columns: expected {list(cols)}, got {list(out.columns)}"
    got = _rows([tuple(r) for r in out.collect()])
    want = _rows(exp)
    if not c["ordered"]:
        got, want = sorted(got, key=_key), sorted(want, key=_key)
    if got != want:
        extra = [g for g in got if g not in want][:4]
        missing = [w for w in want if w not in got][:4]
        msg = f"{len(got)} rows returned, {len(want)} expected"
        if missing:
            msg += f"\n      missing : {missing}"
        if extra:
            msg += f"\n      unexpected: {extra}"
        if not missing and not extra:
            msg += "\n      same rows but different count/order (duplicates? ordered=True?)"
        return False, msg
    return True, ""


def plan_text(df):
    """Physical plan as text, with adaptive execution off so the plan is final. Use in plan-based checks."""
    return df._jdf.queryExecution().executedPlan().toString()


def _log(name, status, mode):
    try:
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".progress")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "log.jsonl"), "a", encoding="utf-8") as f:
            # The container's clock is UTC, so stamp with an explicit offset; the dashboard converts it to YOUR local time when it reads the log.
            f.write(json.dumps({"ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                                "file": os.path.basename(sys.argv[0]), "name": name, "status": status, "mode": mode}) + "\n")
    except Exception:
        pass


def run(problems):
    flt = sys.argv[1].lower() if len(sys.argv) > 1 else ""
    names = [p.name for p in problems]
    if flt and not any(flt in n.lower() for n in names):
        import difflib
        print(f"No problem matches '{sys.argv[1]}'.")
        close = difflib.get_close_matches(flt, names, n=3, cutoff=0.5)
        if close:
            print("Did you mean: " + ", ".join(close) + "?")
        print("Available here: " + ", ".join(names))
        sys.exit(1)
    mode = "refresh" if os.environ.get("DASH_REFRESH") else ("single" if flt else "all")
    # DASH_EXACT=1 (set by the dashboard's Run button): match the whole name, so running `top_n` never also runs `top_n_per_group`
    match = (lambda n: flt == n.lower()) if os.environ.get("DASH_EXACT") else (lambda n: flt in n.lower())
    try:
        import more_cases      # extra test cases on top of the ones written next to each problem
        more_cases.extend(problems)
    except ImportError:
        pass
    spark = get_spark()
    spark.sparkContext.setLogLevel("OFF")   # Spark prints huge stack traces for failing queries; the harness reports the useful line itself
    ok = bad = todo = 0
    for p in problems:
        if flt and not match(p.name):
            continue
        status, msgs = "PASS", []
        try:
            if p.check:
                good, msg = p.check(spark, p.fn)
                if not good:
                    status, msgs = "FAIL", [msg]
            else:
                for i, c in enumerate(p.cases):
                    good, msg = run_case(spark, p.fn, c)
                    if not good:
                        status = "FAIL"
                        msgs.append(f"  case {i}: {msg}")
        except NotImplementedError:
            status = "TODO"
        except Exception:
            status = "FAIL"
            tb = traceback.format_exc().strip().splitlines()
            msgs.append("  raised: " + "\n   ".join(tb[-4:])[:900])
        if status == "PASS":
            ok += 1
            print(f"[PASS] {p.name}  ({len(p.cases) or 1} case(s))")
        elif status == "TODO":
            todo += 1
            print(f"[TODO] {p.name}")
        else:
            bad += 1
            print(f"[FAIL] {p.name}")
            print("\n".join(msgs[:3]))
        _log(p.name, status, mode)
    print(f"\n{ok} passed, {bad} failed, {todo} todo")
    spark.stop()
