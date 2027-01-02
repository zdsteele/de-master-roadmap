"""Running code: the practice page's Run button, its Save button, and the dashboard's Refresh button.

Run never edits your files. DSA: the editor's code is dropped into a throw-away copy of the problem file and run as `python <file> <problem>`.
PySpark: the same copy is run inside the Spark container. SQL: `run_sql.py` grades your query on the Postgres container. Either way the real harness
logs it like a terminal run (it counts for first-solved and reviews), and the attempt itself is saved separately (see store.save_attempt).
Save is the one thing here that writes to a problem file, and only when you click it: it swaps in your function (or SQL answer) and keeps the old one in the database (backups table).
"""
import ast
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

import complexity
import config as C
import problems
import store

_IMPORT = (ast.Import, ast.ImportFrom)


class BadCode(ValueError):
    """The editor's text can't be run or saved; the message is shown to the user."""


class Conflict(RuntimeError):
    """The .py file changed since the page last read it, so saving could overwrite newer work."""


# ---------------------------------------------------------------- practice page
def _split_code(src, func):
    """Editor text -> (the function's source, import statements typed above it, the function's line number in the editor)."""
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        bad = src.split("\n")[e.lineno - 1].strip() if e.lineno else ""
        raise BadCode(f"SyntaxError: {e.msg} (line {e.lineno})\n    {bad}") from None
    defs = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
    # print() calls and other experiments UNDER the function are for "Run code": the tests, Save and Complexity leave them out
    below = [n for n in tree.body if defs and n.lineno > defs[0].end_lineno and not isinstance(n, _IMPORT + (ast.FunctionDef, ast.ClassDef))]
    if below:
        src = "\n".join(src.split("\n")[:below[0].lineno - 1])
        tree = ast.parse(src)
    imports = [n for n in tree.body if isinstance(n, _IMPORT)]
    if len(defs) != 1 or defs[0].name != func or len(defs) + len(imports) != len(tree.body):
        raise BadCode(f"This editor holds exactly one definition, `{func}` (the tests call it by that name), plus optional import lines.\n"
                      "Put helper functions inside it as nested functions.")
    import_lines = {i for n in imports for i in range(n.lineno - 1, n.end_lineno)}
    body = "\n".join(l for i, l in enumerate(src.split("\n")) if i not in import_lines).strip("\n")
    return body, [ast.get_source_segment(src, n) for n in imports], defs[0].lineno


def _copy_with(text, lines, tree, node, body, imports):
    """The problem file's text with your function in place of the original, plus any new imports in the file's import block."""
    have = {problems.norm(ast.get_source_segment(text, n)) for n in tree.body if isinstance(n, _IMPORT)}
    new = [seg for seg in imports if problems.norm(seg) not in have]
    out = lines[:node.lineno - 1] + body.split("\n") + lines[node.end_lineno:]
    if new:
        at = max((n.end_lineno for n in tree.body if isinstance(n, _IMPORT) and n.end_lineno < node.lineno), default=0)
        out[at:at] = [l for seg in new for l in seg.split("\n")]
    return "\n".join(out)


def _execute_local(it, code):
    """DSA: run `code` as the problem's file in a temp folder. -> (status or None, output, script path)."""
    env = dict(os.environ, DASH_EXACT="1", PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONUNBUFFERED="1",
               PYTHONPATH=str(C.DSA) + os.pathsep + os.environ.get("PYTHONPATH", ""))      # so the copy can `import harness`
    env.pop("DASH_REFRESH", None)                                    # a Run IS a deliberate single run
    tmp = Path(tempfile.mkdtemp(prefix="dsa_run_"))
    script = tmp / it["file"]                                        # same file name: the harness logs it under the real problem file
    try:
        script.write_text(code, encoding="utf-8")
        try:
            r = subprocess.run([sys.executable, "-u", str(script), it["name"]], cwd=tmp, capture_output=True, timeout=C.RUN_TIMEOUT, env=env)
            return None, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace"), script
        except subprocess.TimeoutExpired as e:
            out = (e.stdout or b"").decode("utf-8", "replace") + (e.stderr or b"").decode("utf-8", "replace")
            return "TIMEOUT", out + f"\n[TIMEOUT] stopped after {C.RUN_TIMEOUT}s. Infinite loop, or far too slow? (not logged)", script
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


_SPARK_NOISE = re.compile(r' (INFO|WARN) |^WARNING|log4j|SLF4J|^Setting default|^Using Spark|^\{"ts":')   # Spark's own log lines; the harness prints the useful error itself


def _docker(*args, timeout, stdin=None):
    try:
        return subprocess.run(["docker", *args], capture_output=True, timeout=timeout, input=stdin)
    except FileNotFoundError:
        raise BadCode("Docker is not installed or not on PATH.") from None


def _docker_reachable():
    """True if the Docker engine answers (Docker Desktop is open and finished starting)."""
    try:
        return _docker("info", timeout=20).returncode == 0
    except subprocess.TimeoutExpired:
        return False


def _spark_up():
    return bool(_docker("ps", "--filter", f"name=^{C.SPARK_CONTAINER}$", "--filter", "status=running", "-q", timeout=20).stdout.strip())


def _ensure_spark():
    """PySpark runs go through the spark-master container. If it is not running, start it (`docker compose up -d spark-master` in the cluster folder).
    -> True if it had to be started. Raises BadCode with the next step when it can't (e.g. Docker Desktop is closed)."""
    if _spark_up():
        return False
    if not _docker_reachable():
        raise BadCode(f"The Spark container `{C.SPARK_CONTAINER}` is not running and Docker itself is not reachable. "
                      "Open Docker Desktop, wait until it says it is running, then press Run again.")
    try:
        r = _docker("compose", "-f", str(C.CLUSTER / "docker-compose.yml"), "up", "-d", C.SPARK_CONTAINER, timeout=C.COMPOSE_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise BadCode(f"The Spark container did not start within {C.COMPOSE_TIMEOUT}s. Try again in a minute, or start it yourself:\n"
                      f"    cd spark_cluster\n    docker compose up -d {C.SPARK_CONTAINER}") from None
    if r.returncode != 0 or not _spark_up():
        raise BadCode("The Spark container could not be started:\n" + (r.stderr.decode("utf-8", "replace").strip()[-600:] or "no output from docker compose"))
    return True


def _execute_spark(it, code):
    """PySpark: copy `code` into the Spark container under the problem file's own name and run it there with the real harness (so the run is logged
    exactly like `run.ps1` does). -> (status or None, output, script path inside the container)"""
    started = _ensure_spark()
    note = f"The Spark container was not running, so it was started for you (docker compose up -d {C.SPARK_CONTAINER}).\n\n" if started else ""
    tmp = f"/tmp/pyrun/{uuid.uuid4().hex[:8]}"
    script = f"{tmp}/{it['file']}"                                   # same file name: the harness logs it under the real problem file
    try:
        _docker("exec", "-i", C.SPARK_CONTAINER, "sh", "-c", f"mkdir -p {tmp} && cat > {script}", timeout=30, stdin=code.encode("utf-8"))
        try:
            r = _docker("exec", "-e", f"PYTHONPATH={C.SPARK_HARNESS_DIR}", "-e", "DASH_EXACT=1", C.SPARK_CONTAINER, "/opt/spark/bin/spark-submit",
                        "--master", "local[2]", "--conf", f"spark.driver.host={C.SPARK_CONTAINER}", "--conf", "spark.ui.enabled=false",
                        script, it["name"], timeout=C.RUN_TIMEOUT_SPARK)
        except subprocess.TimeoutExpired:
            _docker("exec", C.SPARK_CONTAINER, "pkill", "-f", tmp, timeout=20)
            return "TIMEOUT", f"[TIMEOUT] stopped after {C.RUN_TIMEOUT_SPARK}s. (not logged)", script
        text = r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
        return None, note + "\n".join(l for l in text.replace("\r\n", "\n").split("\n") if not _SPARK_NOISE.search(l)), script
    finally:
        _docker("exec", C.SPARK_CONTAINER, "rm", "-rf", tmp, timeout=20)


def _verdict(output):
    """The harness prints [PASS] / [FAIL] / [TODO] (run_sql.py also [ERR ] for a query that errors, which it logs as a FAIL)."""
    m = re.search(r"^\[(PASS|FAIL|TODO|ERR)\s*\]", output, re.M)
    return {"ERR": "FAIL"}.get(m.group(1), m.group(1)) if m else "ERROR"


def _run_python(it, source):
    """DSA and PySpark: the editor holds one function (plus optional imports); it is spliced into a copy of the problem file and run."""
    text, lines, tree, node = problems.read_source(it)
    src = source.replace("\r\n", "\n").rstrip()
    body, imports, editor_line = _split_code(src, it["func"])
    code = _copy_with(text, lines, tree, node, body, imports)
    status, output, script = (_execute_spark if it["kind"] == "PySpark" else _execute_local)(it, code)

    # tracebacks: say "your code" and number lines the way the editor does
    new_node = problems.top(ast.parse(code), it["func"])
    delta = new_node.lineno - editor_line
    inside = lambda n: new_node.lineno <= n <= new_node.end_lineno
    output = output.replace("\r\n", "\n").replace(str(script), "your code")
    output = re.sub(r'(File "your code", line )(\d+)', lambda m: m.group(1) + str(int(m.group(2)) - delta if inside(int(m.group(2))) else m.group(2)), output)

    status = status or _verdict(output)
    if problems.norm(body) != problems.norm(problems.stub(node, lines)):   # an untouched blank editor isn't an attempt
        store.save_attempt(it, src, status)
    return {"status": status, "output": output[-20000:]}


def measure_complexity(it, source):
    """The Complexity button: your editor's code goes into a throw-away copy of the problem file (like Run) and 01_dsa/bench.py times it and measures its
    memory on bigger and bigger inputs. -> {error} or what complexity.analyse() makes of the measurements (verdicts and curves)."""
    if it["kind"] != "DSA":
        return {"error": "Complexity measuring is only available for the DSA problems."}
    text, lines, tree, node = problems.read_source(it)
    body, imports, _ = _split_code(source.replace("\r\n", "\n").rstrip(), it["func"])
    code = _copy_with(text, lines, tree, node, body, imports)
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONPATH=str(C.DSA) + os.pathsep + os.environ.get("PYTHONPATH", ""))
    with tempfile.TemporaryDirectory(prefix="dsa_bench_") as d:
        script = Path(d) / it["file"]
        script.write_text(code, encoding="utf-8")
        try:
            r = subprocess.run([sys.executable, "-u", str(C.DSA / "bench.py"), str(script), it["func"]], cwd=d, capture_output=True, timeout=C.RUN_TIMEOUT_BENCH, env=env)
        except subprocess.TimeoutExpired:
            return {"error": f"Stopped after {C.RUN_TIMEOUT_BENCH}s. Is something looping forever on a bigger input?"}
    out = r.stdout.decode("utf-8", "replace")
    if "@@BENCH@@" not in out:
        return {"error": "The measuring script produced no result:\n" + (r.stderr.decode("utf-8", "replace") or out)[-1500:]}
    raw = json.loads(out.split("@@BENCH@@")[-1])
    return {**complexity.analyse(raw, source), "note": raw.get("note", "")} if not raw.get("error") else {"error": raw["error"]}


def _postgres_up():
    try:
        socket.create_connection((os.environ.get("PGHOST", "127.0.0.1"), int(os.environ.get("PGPORT", "55432"))), timeout=1).close()
        return True
    except OSError:
        return False


def _ensure_postgres():
    """The SQL grader needs the Postgres container. If nothing answers on its port, start it (`docker compose up -d --wait` in 02_sql, which waits for the
    container's healthcheck). -> True if it had to be started. Raises BadCode with the next step when it can't (e.g. Docker Desktop is closed)."""
    if _postgres_up():
        return False
    if not _docker_reachable():
        raise BadCode("Postgres is not running and Docker itself is not reachable. Open Docker Desktop, wait until it says it is running, then press Run again.")
    try:
        r = _docker("compose", "-f", str(C.ROOT / "02_sql" / "docker-compose.yml"), "up", "-d", "--wait", timeout=C.COMPOSE_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise BadCode(f"Postgres did not become ready within {C.COMPOSE_TIMEOUT}s. Try again in a minute, or look at it with `docker compose logs` in 02_sql.") from None
    if r.returncode != 0 or not _postgres_up():
        raise BadCode("Postgres could not be started:\n" + (r.stderr.decode("utf-8", "replace").strip()[-600:] or "no output from docker compose"))
    return True


def _run_sql(it, source):
    """SQL: your query goes into a throw-away answers file and `run_sql.py N --mine --answers <file> --log` grades it (and logs it) on the real Postgres."""
    src = source.replace("\r\n", "\n").strip()
    if not src:
        raise BadCode("The editor is empty.")
    started = _ensure_postgres()
    with tempfile.TemporaryDirectory(prefix="sql_run_") as d:
        answers = Path(d) / "answers.sql"
        answers.write_text(f"--@{it['name']}\n{src}\n", encoding="utf-8")
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
        env.pop("DASH_REFRESH", None)                                # a Run IS a deliberate single run
        try:
            r = subprocess.run([sys.executable, "run_sql.py", it["name"][1:], "--mine", "--answers", str(answers), "--log"], cwd=C.SQL,
                               capture_output=True, timeout=C.RUN_TIMEOUT_SQL, env=env)
            output = r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
            status = _verdict(output)
        except subprocess.TimeoutExpired:
            output, status = f"[TIMEOUT] stopped after {C.RUN_TIMEOUT_SQL}s. (not logged)", "TIMEOUT"
    store.save_attempt(it, src, status)
    note = "Postgres was not running, so it was started for you (docker compose up -d in 02_sql).\n\n" if started else ""
    return {"status": status, "output": note + output.replace("\r\n", "\n")[-20000:]}


def run_attempt(it, source):
    """Test `source` (the editor's text) against problem `it`. -> {status, output}"""
    try:
        return (_run_sql if it["kind"] == "SQL" else _run_python)(it, source)
    except BadCode as e:
        return {"status": "ERROR", "output": f"{e}\n\nNothing was run."}


# ---------------------------------------------------------------- Run code button
_FIRST_CASE = """import sys, runpy, harness
def run(*problems):
    t = next(x for x in problems if x.name == sys.argv[2])
    if getattr(t.fn, '__name__', '') == sys.argv[3]:
        print('@@' + repr(t.cases[0][0]))
harness.run = run
runpy.run_path(sys.argv[1], run_name='__main__')
"""


def _python_env():
    return dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONUNBUFFERED="1", PYTHONPATH=str(C.DSA) + os.pathsep + os.environ.get("PYTHONPATH", ""))


def _example_args(it):
    """The first test case's arguments, when the test calls your function directly (not through a helper that builds lists or trees). Else None."""
    try:
        r = subprocess.run([sys.executable, "-c", _FIRST_CASE, str(problems.path_of(it)), it["name"], it["func"]], capture_output=True, timeout=C.RUN_TIMEOUT, env=_python_env())
        found = [l[2:] for l in r.stdout.decode("utf-8", "replace").splitlines() if l.startswith("@@")]
        args = ast.literal_eval(found[0]) if found else None
    except (subprocess.TimeoutExpired, ValueError, SyntaxError):
        return None
    return args if args is not None and len(repr(args)) <= 300 else None


def _calls(src, func):
    """Does anything outside the function itself mention it, i.e. does your code call it? (True when the code can't be parsed: let Python report that.)"""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return True
    rest = [n for n in tree.body if not (isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name == func)]
    return any(isinstance(x, ast.Name) and x.id == func for n in rest for x in ast.walk(n))


def _nothing_printed(it, src):
    """What to say when the code ran but showed nothing and could not be called for you."""
    msg = ("Your code ran, but nothing was printed. A print() INSIDE a function only shows when something calls the function.\n"
           "Add a line under your function (not indented) that calls it with your own values.\n")
    if "ListNode" in src:
        msg += "Linked lists: build_list([1, 2, 3]) makes one, and to_list(head) turns it back into a list you can print.\n"
    if "TreeNode" in src:
        msg += "Trees: build_tree([1, 2, 3]) makes one, and tree_to_level(root) turns it back into a list you can print.\n"
    return msg


# Runs inside the dashboard's Python, in 02_sql: your query on the practice data, printed as a table. Rolled back, never graded.
_SQL_ONLY = """import sys, psycopg2, run_sql
sql = open(sys.argv[1], encoding='utf-8').read()
con = run_sql.connect()
try:
    cols, rows = run_sql.run(con, sql)
except psycopg2.Error as e:
    sys.exit((e.pgerror or str(e)).strip())
print(run_sql.table(cols, rows, limit=100) if cols else 'The statement ran and returned no table.')
"""

# Runs inside the Spark container: your code with `spark` and the first test case's DataFrames (`inputs`) ready. Never graded.
_SPARK_ONLY = """import os, runpy, sys, traceback
import harness_spark as h
original, user, name, func, call = sys.argv[1:]
found = []
h.run = lambda problems: found.extend(p for p in problems if p.name == name)
runpy.run_path(original, run_name='__main__')
spark = h.get_spark()
spark.sparkContext.setLogLevel('OFF')
case = found[0].cases[0] if found and found[0].cases else None

def sample():
    # Small made-up data for the problems that are tested on the plan and so have no example table: (tables, other arguments)
    from pyspark.sql import functions as F
    if name == 'join_with_broadcast':
        spark.conf.set('spark.sql.autoBroadcastJoinThreshold', '-1')   # as the test does, so only your hint can broadcast
        return [spark.createDataFrame([(i, i * 10) for i in range(6)], 'id long, v long'),
                spark.createDataFrame([(1, 'one'), (2, 'two')], 'id long, label string')], []
    if name == 'fewer_partitions':
        return [spark.range(0, 100, 1, 8)], [2]
    if name == 'partition_by_key':
        return [spark.range(0, 30).withColumn('key', F.col('id') % 7)], [3]
    if name == 'label_length':
        return [spark.createDataFrame([('Ada',), ('Plato',), ('Turing',), ('Bo',)], 'name string')], []
    if name == 'approx_distinct_users':
        return [spark.range(0, 200000).select((F.col('id') % 10000).alias('user_id'))], []
    if name == 'lookup_by_id':
        path = os.path.join(os.path.dirname(user), 'people.parquet')
        spark.range(1000).select('id', F.concat(F.lit('n'), F.col('id').cast('string')).alias('name'), F.rand(1).alias('junk')).write.parquet(path)
        return [], [spark, path]
    return None

made = None if case or call != 'yes' else sample()
inputs = [spark.createDataFrame(rows, ddl) for ddl, rows in case['inputs']] if case else made[0] if made else []
args = list(case['args']) if case else made[1] if made else []
try:
    ns = runpy.run_path(user, init_globals={'spark': spark, 'inputs': inputs}, run_name='__main__')
    if call == 'yes' and (case or made):
        if made:
            print('This problem has no example table, so Run made some sample data.', chr(10))
        if made and name == 'lookup_by_id':
            print('Data in the Parquet folder at `path` (first 5 rows):')
            spark.read.parquet(args[1]).show(5, False)
        if made and name in ('fewer_partitions', 'partition_by_key'):
            print('Input partitions:', inputs[0].rdd.getNumPartitions())
        for i, df in enumerate(inputs, 1):
            print('Input' + (f' {i}' if len(inputs) > 1 else '') + ':')
            df.show(20 if case else 8, False)
        if args and name != 'lookup_by_id':
            print('Other arguments:', ', '.join(map(repr, args)), chr(10))
        try:
            out = ns[func](*inputs, *args)
        except NotImplementedError:
            print('Your function is still the blank starting code, so there is no result yet.')
        else:
            print('Your result:')
            if out is None:
                print('None (the function does not return anything; return a DataFrame)')
            elif hasattr(out, 'show'):
                out.show(50 if case else 20, False)
                if made and name in ('fewer_partitions', 'partition_by_key'):
                    from pyspark.sql import functions as F
                    print('Result partitions:', out.rdd.getNumPartitions())
                    columns = ['partition', 'key'] if name == 'partition_by_key' else ['partition']
                    out.withColumn('partition', F.spark_partition_id()).groupBy(*columns).count().orderBy(*columns).show(50, False)
                if made:
                    print('Your plan:')
                    out.explain()
            else:
                print(repr(out))
    elif call == 'yes':
        print('This problem has no example table to call your function with. Call it yourself under the function; `spark` is ready to use.')
except Exception as e:
    mine = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == user]
    for f in mine:
        print(f'File "your code", line {f.lineno}\\n    {f.line}')
    print(type(e).__name__ + ': ' + chr(10).join(str(e).strip().splitlines()[:12]))
    sys.exit(1)
finally:
    spark.stop()
"""


def _query_only(it, source):
    """Run code for SQL: show what your query returns."""
    src = source.replace("\r\n", "\n").strip()
    if not src:
        raise BadCode("The editor is empty.")
    started = _ensure_postgres()
    with tempfile.TemporaryDirectory(prefix="sql_code_") as d:
        query = Path(d) / "query.sql"
        query.write_text(src, encoding="utf-8")
        try:
            r = subprocess.run([sys.executable, "-c", _SQL_ONLY, str(query)], cwd=C.SQL, capture_output=True, timeout=C.RUN_TIMEOUT_SQL,
                               env=dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1"))
            output = r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")
            status = "ERROR" if r.returncode else "RAN"
        except subprocess.TimeoutExpired:
            output, status = f"[TIMEOUT] stopped after {C.RUN_TIMEOUT_SQL}s.", "TIMEOUT"
    note = "Postgres was not running, so it was started for you (docker compose up -d in 02_sql).\n\n" if started else ""
    return {"status": status, "output": note + output.replace("\r\n", "\n")[-20000:]}


def _spark_only(it, source):
    """Run code for PySpark: run the editor's code in the Spark container. If nothing calls your function, it is called on the first test case's tables."""
    text, lines, tree, node = problems.read_source(it)
    src = source.replace("\r\n", "\n").rstrip()
    above = lines[:min([node.lineno] + [d.lineno for d in node.decorator_list]) - 1]
    call = "no" if _calls(src, it["func"]) else "yes"
    started = _ensure_spark()
    note = f"The Spark container was not running, so it was started for you (docker compose up -d {C.SPARK_CONTAINER}).\n\n" if started else ""
    tmp = f"/tmp/pycode/{uuid.uuid4().hex[:8]}"
    files = {"original.py": text, "user.py": "\n".join(above + src.split("\n")), "driver.py": _SPARK_ONLY}
    try:
        for name, body in files.items():
            _docker("exec", "-i", C.SPARK_CONTAINER, "sh", "-c", f"mkdir -p {tmp} && cat > {tmp}/{name}", timeout=30, stdin=body.encode("utf-8"))
        try:
            r = _docker("exec", "-e", f"PYTHONPATH={C.SPARK_HARNESS_DIR}", "-e", "PYTHONUNBUFFERED=1", C.SPARK_CONTAINER, "/opt/spark/bin/spark-submit",
                        "--master", "local[2]", "--conf", f"spark.driver.host={C.SPARK_CONTAINER}", "--conf", "spark.ui.enabled=false",
                        f"{tmp}/driver.py", f"{tmp}/original.py", f"{tmp}/user.py", it["name"], it["func"], call, timeout=C.RUN_TIMEOUT_SPARK)
        except subprocess.TimeoutExpired:
            _docker("exec", C.SPARK_CONTAINER, "pkill", "-f", tmp, timeout=20)
            return {"status": "TIMEOUT", "output": f"[TIMEOUT] stopped after {C.RUN_TIMEOUT_SPARK}s."}
    finally:
        _docker("exec", C.SPARK_CONTAINER, "rm", "-rf", tmp, timeout=20)
    out, err = (x.decode("utf-8", "replace").replace("\r\n", "\n") for x in (r.stdout, r.stderr))
    # stderr loses Spark's log lines; stdout only loses the one-line JSON error dump PySpark's logger prints there
    output = "\n".join(l for l in out.split("\n") if not l.startswith('{"ts":')) + "\n".join(l for l in err.split("\n") if not _SPARK_NOISE.search(l))
    output = output.replace(f"{tmp}/user.py", "your code")
    output = re.sub(r'(File "your code", line )(\d+)', lambda m: m.group(1) + str(max(1, int(m.group(2)) - len(above))), output)
    if not output.strip():
        output = "Your code ran, but nothing was printed. Use print(...) or a DataFrame's .show() to see something.\n"
    return {"status": "ERROR" if r.returncode else "RAN", "output": note + output[-20000:]}


def run_code(it, source):
    """Run the editor's code and show the result. No tests, nothing recorded. -> {status, output}
    DSA: run as a script. SQL: show what the query returns. PySpark: run it in Spark."""
    if it["kind"] != "DSA":
        try:
            return (_query_only if it["kind"] == "SQL" else _spark_only)(it, source)
        except BadCode as e:
            return {"status": "ERROR", "output": f"{e}\n\nNothing was run."}
    return _run_script(it, source)


def _run_script(it, source):
    """DSA: run the editor's text as a script, with the problem file's imports and helpers loaded.
    If nothing in it calls your function, it is called once with the first test case, so a print() inside it shows."""
    text, lines, tree, node = problems.read_source(it)
    src = source.replace("\r\n", "\n").rstrip()
    above = lines[:min([node.lineno] + [d.lineno for d in node.decorator_list]) - 1]        # nothing after the function, so the tests never start
    code, note = above + src.split("\n"), ""
    args = None if problems.norm(src) == problems.norm(problems.stub(node, lines)) or _calls(src, it["func"]) else _example_args(it)
    if args is not None:
        call = f"{it['func']}({', '.join(map(repr, args))})"
        note = f"Nothing in your code called the function, so it was called for you with the first test case:\n    {call}\n\n"
        code += ["", f"print('returned:', repr({call}))"]
    with tempfile.TemporaryDirectory(prefix="dsa_code_") as d:
        script = Path(d) / it["file"]
        script.write_text("\n".join(code), encoding="utf-8")
        try:
            r = subprocess.run([sys.executable, "-u", str(script)], cwd=d, capture_output=True, timeout=C.RUN_TIMEOUT, env=_python_env(), stdin=subprocess.DEVNULL)
            out, err, status = r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace"), "ERROR" if r.returncode else "RAN"
        except subprocess.TimeoutExpired as e:
            out, err, status = (e.stdout or b"").decode("utf-8", "replace")[-5000:], f"\n[TIMEOUT] stopped after {C.RUN_TIMEOUT}s. Infinite loop?", "TIMEOUT"
        # tracebacks: say "your code" and number lines the way the editor does
        err = re.sub(r'(File "your code", line )(\d+)', lambda m: m.group(1) + str(int(m.group(2)) - len(above) if int(m.group(2)) > len(above) else m.group(2)),
                     err.replace(str(script), "your code"))
    output = (out + err).replace("\r\n", "\n")
    if status == "RAN" and not output.strip():
        output = _nothing_printed(it, src)
    return {"status": status, "output": (note + output)[-20000:]}


# ---------------------------------------------------------------- Save button
def _write_text(path, text):
    """Replace a file's content atomically, keeping its own line endings."""
    nl = "\r\n" if b"\r\n" in path.read_bytes() else "\n"
    tmp = path.with_name(path.name + ".tmp")
    try:
        tmp.write_bytes(text.replace("\n", nl).encode("utf-8"))
        os.replace(tmp, path)
    except OSError as e:
        tmp.unlink(missing_ok=True)
        raise BadCode(f"Could not write {path.name}: {e}. Nothing was saved.") from None


def _changed():
    return Conflict("What is in the file changed since you opened this page (edited elsewhere?). Reload the page, check it, then save again. Nothing was saved.")


def _save_python(it, source, base):
    text, lines, tree, node = problems.read_source(it)
    src = source.replace("\r\n", "\n").rstrip()
    body, imports, _ = _split_code(src, it["func"])
    current, stub = problems.function_source(lines, node), problems.stub(node, lines)
    if problems.norm(base) != problems.norm(current):
        raise _changed()
    if problems.norm(body) == problems.norm(stub):
        raise BadCode("That's the blank starting code. Saving it would erase what is in the file. Nothing was saved.")
    new_text = _copy_with(text, lines, tree, node, body, imports)
    new_node = problems.top(ast.parse(new_text), it["func"])
    first = lambda n: (ast.get_docstring(n) or "").strip().split("\n")[0]
    if first(new_node) != first(node):
        raise BadCode("Keep the problem's docstring (its first line is how the dashboard identifies the problem). Nothing was saved.")
    if problems.norm(current) != problems.norm(stub):
        store.save_backup(it, current)
    _write_text(problems.path_of(it), new_text)
    _, new_lines, _, new_node = problems.read_source(it)
    return {"source": problems.function_source(new_lines, new_node), "stub": problems.stub(new_node, new_lines)}


def _save_sql(it, source, base):
    src = source.replace("\r\n", "\n").strip("\n").rstrip()
    lines, start, lead, end = problems.sql_block(it)
    current = "\n".join(lines[lead:end]).strip("\n")
    if problems.norm(base) != problems.norm(current):
        raise _changed()
    if not src.strip():
        raise BadCode("The editor is blank. Saving it would erase what is in the file. Nothing was saved.")
    if current.strip():
        store.save_backup(it, current)
    trailing = next((i for i, l in enumerate(reversed(lines[lead:end])) if l.strip()), len(lines[lead:end]))     # blank lines that follow the answer
    _write_text(problems.path_of(it), "\n".join(lines[:lead] + src.split("\n") + [""] * max(1, trailing) + lines[end:]))
    return {"source": src, "stub": ""}


def save_solution(it, source, base):
    """Replace the problem's code in its file with the editor's code (the Python function, or the SQL answer under its `--@Qn` marker). `base` = what the page
    last saw there: if the file no longer matches it, nothing is written. The replaced version goes to the backups table. -> {source, stub}"""
    return (_save_sql if it["kind"] == "SQL" else _save_python)(it, source, base)


# ---------------------------------------------------------------- Refresh button
def _refresh_sql(env):
    """run_sql.py logs its own results; this just runs it (needs the Postgres container up, otherwise it exits quietly)."""
    try:
        r = subprocess.run([sys.executable, "run_sql.py"], cwd=C.SQL, capture_output=True, text=True, timeout=120, env=env)
    except Exception as e:
        return f"SQL skipped: {str(e)[:100]}"
    return "" if "passed," in r.stdout else "SQL skipped: Postgres is not running (docker compose up -d in 02_sql)"


def _refresh_pyspark():
    """Needs Docker + the stage1 cluster up."""
    files = sorted(C.PYS.glob("[0-9][0-9]_*.py"))
    ok = 0
    for py in files:
        try:
            r = subprocess.run(["docker", "compose", "exec", "-T", "-e", "DASH_REFRESH=1", "spark-master", "/opt/spark/bin/spark-submit",
                                "--master", "local[2]", "--conf", "spark.driver.host=spark-master", "--conf", "spark.ui.enabled=false",
                                f"{C.SPARK_HARNESS_DIR}/{py.name}"], cwd=C.CLUSTER, capture_output=True, text=True, timeout=400)
            ok += "passed," in r.stdout
        except Exception as e:                                       # docker missing / cluster down / timeout
            return f"PySpark skipped: {str(e)[:120]}"
    return f"PySpark: ran {ok}/{len(files)} files" + ("" if ok else " - is the cluster up? (docker compose up -d)")


def refresh(spark=False):
    """Re-run every DSA file and the SQL grader (and optionally the PySpark files) tagged as dashboard runs, so they never count as 'yours'.
    -> a short note for the UI ('' when all went fine)."""
    env = dict(os.environ, DASH_REFRESH="1")
    for py in sorted(C.DSA.glob("[0-9][0-9]_*.py")):
        subprocess.run([sys.executable, py.name], cwd=C.DSA, capture_output=True, text=True, timeout=120, env=env)
    notes = [_refresh_sql(env)]
    if spark:
        notes.append(_refresh_pyspark())
    return " | ".join(n for n in notes if n)
