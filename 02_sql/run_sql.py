"""Grade your answers in sql_problems.sql against solutions.sql on a real PostgreSQL.
   docker compose up -d            (once, in this folder)
   python run_sql.py [N ...] [--mine] [--show] [--answers FILE]
     --mine  print the result table of YOUR query (columns + rows) even when it passes - use this while developing
     --show  print the reference result of the solution
     --log   record the run in the progress log even with --answers (the dashboard's Run button uses this)
Each question is graded on the seed data (setup.sql) and then on the extra datasets listed for it in variants.sql (NULLs, ties, boundary dates ...).
Needs psycopg2:  pip install psycopg2-binary
"""
import datetime
import decimal
import os
import re
import sys
from pathlib import Path

import psycopg2

HERE = Path(__file__).parent


def log_result(n, status, mode):
    """Record the result in the shared progress database (.progress/progress.db) so the dashboard sees SQL work, like the DSA/PySpark harnesses do."""
    try:
        sys.path.insert(0, str(HERE.parent / "tools"))
        import progress_db
        progress_db.log_run("02_sql", f"Q{n}", status, mode)
    except Exception:
        pass                                     # logging must never break a grading run


def load(path):
    out = {}
    text = Path(path).read_text(encoding="utf-8")
    for m in re.finditer(r"^--@Q(\d+)\s*$(.*?)(?=^--@Q|\Z)", text, re.S | re.M):
        body = "\n".join(l for l in m.group(2).splitlines() if not l.strip().startswith("--")).strip()
        out[int(m.group(1))] = body.rstrip(";").strip()
    return out


def load_variants(path):
    """variants.sql -> {question number: [(name, description, sql)]}. Header line:  --@variant Q7,Q6 name | description"""
    out = {}
    text = Path(path).read_text(encoding="utf-8") if Path(path).exists() else ""
    for m in re.finditer(r"^--@variant[ \t]+(Q\d+(?:,Q\d+)*)[ \t]+(\w+)[ \t]*\|?[ \t]*([^\n]*)\n(.*?)(?=^--@variant|\Z)", text, re.S | re.M):
        sql = "\n".join(l for l in m.group(4).splitlines() if not l.strip().startswith("--")).strip()
        for q in m.group(1).split(","):
            out.setdefault(int(q[1:]), []).append((m.group(2), m.group(3).strip(), sql))
    return out


def check_variants(con, ref_sql, my_sql, variants):
    """Run the reference and your query on each extra dataset. -> None if all agree, else a dict describing the first one that does not."""
    for name, desc, setup in variants:
        scols, srows = run(con, ref_sql, setup)
        try:
            mcols, mrows = run(con, my_sql, setup)
        except psycopg2.Error as e:
            return {"name": name, "desc": desc, "error": (e.pgerror or str(e)).strip().splitlines()[0], "scols": scols, "srows": srows}
        if norm(mrows) != norm(srows):
            return {"name": name, "desc": desc, "mcols": mcols, "mrows": mrows, "scols": scols, "srows": srows}
    return None


def connect():
    try:
        con = psycopg2.connect(host=os.environ.get("PGHOST", "127.0.0.1"), port=int(os.environ.get("PGPORT", "55432")),
                               user="practice", password="practice", dbname="practice", connect_timeout=5)
    except psycopg2.OperationalError as e:
        sys.exit(f"Cannot reach Postgres: {str(e).strip().splitlines()[0]}\nStart it with:  docker compose up -d   (in {HERE})")
    con.autocommit = True
    con.cursor().execute((HERE / "setup.sql").read_text(encoding="utf-8"))   # fresh tables + data on every run
    con.autocommit = False
    return con


def _v(v):
    if isinstance(v, (float, decimal.Decimal)):
        return round(float(v), 2)
    if isinstance(v, (datetime.datetime, datetime.date)):
        return v.isoformat(sep=" ") if isinstance(v, datetime.datetime) else v.isoformat()
    return v


def norm(rows):
    return sorted((tuple(_v(v) for v in r) for r in rows), key=lambda r: [(v is None, str(v)) for v in r])


def table(cols, rows, limit=25):
    """Aligned text table, like psql."""
    data = [[("NULL" if v is None else str(_v(v))) for v in r] for r in rows[:limit]]
    w = [max([len(str(c))] + [len(r[i]) for r in data]) for i, c in enumerate(cols)]
    line = lambda cells: " | ".join(c.ljust(w[i]) for i, c in enumerate(cells))
    out = [line([str(c) for c in cols]), "-+-".join("-" * x for x in w)] + [line(r) for r in data]
    if len(rows) > limit:
        out.append(f"... {len(rows) - limit} more rows")
    return "\n".join("   " + l for l in out) + f"\n   ({len(rows)} row{'s' if len(rows) != 1 else ''})"


def run(con, sql, setup=""):
    cur = con.cursor()
    try:
        cur.execute("SET LOCAL statement_timeout = '5s'")
        if setup:
            cur.execute(setup)               # an extra dataset (variants.sql): changes the seed data inside this transaction only
        cur.execute(sql)
        cols = [d[0] for d in cur.description] if cur.description else []
        return cols, (cur.fetchall() if cur.description else [])
    finally:
        con.rollback()                       # your query can never change the seed data for the next question


def main():
    args = sys.argv[1:]
    show, mine_out = "--show" in args, "--mine" in args
    ans_file = args[args.index("--answers") + 1] if "--answers" in args else "sql_problems.sql"
    nums = [int(a) for a in args if a.isdigit()]
    sols, mine = load(HERE / "solutions.sql"), load(HERE / ans_file)
    variants = load_variants(HERE / "variants.sql")
    con = connect()
    # single = you named question(s); all = whole file; refresh = dashboard button. Reference-solution checks (--answers) are never logged.
    mode = "refresh" if os.environ.get("DASH_REFRESH") else ("single" if nums else "all")
    log = "--answers" not in args or "--log" in args
    ok = todo = 0
    for n in nums or sorted(sols):
        scols, srows = run(con, sols[n])
        if show:
            print(f"\nQ{n} reference: {scols}")
            for r in norm(srows):
                print("  ", r)
        if not mine.get(n):
            todo += 1
            print(f"[TODO] Q{n}")
            log and log_result(n, "TODO", mode)
            continue
        try:
            mcols, rows = run(con, mine[n])
        except psycopg2.Error as e:
            print(f"[ERR ] Q{n}: {(e.pgerror or str(e)).strip().splitlines()[0]}")
            log and log_result(n, "FAIL", mode)
            continue
        good = norm(rows) == norm(srows)
        extra = check_variants(con, sols[n], mine[n], variants.get(n, [])) if good else None   # also right on the extra datasets?
        passed = good and not extra
        if passed:
            print(f"[PASS] Q{n}")
            if variants.get(n):
                print(f"   also correct on {len(variants[n])} extra dataset{'s' if len(variants[n]) != 1 else ''}: " + ", ".join(v[0] for v in variants[n]))
        elif extra:
            print(f"[FAIL] Q{n}: right on the practice data, wrong on the extra dataset '{extra['name']}'")
            print(f"   what is different there: {extra['desc']}")
        else:
            print(f"[FAIL] Q{n}: expected {len(srows)} rows, got {len(rows)}")
        ok += passed
        log and log_result(n, "PASS" if passed else "FAIL", mode)
        if mine_out and good and not extra:
            print("   your result:")
            print(table(mcols, sorted(rows, key=lambda r: [(v is None, str(v)) for v in r])))
        if extra:
            if "error" in extra:
                print(f"   your query failed there: {extra['error']}")
            else:
                print("   your result there:")
                print(table(extra["mcols"], sorted(extra["mrows"], key=lambda r: [(v is None, str(v)) for v in r])))
            print("   expected there (column order matters, names don't):")
            print(table(extra["scols"], norm(extra["srows"])))
        if not good:
            print("   your result:")
            print(table(mcols, sorted(rows, key=lambda r: [(v is None, str(v)) for v in r])))
            print("   expected (column order matters, names don't):")
            print(table(scols, norm(srows)))
    print(f"\n{ok} passed, {todo} todo")


if __name__ == "__main__":
    main()
