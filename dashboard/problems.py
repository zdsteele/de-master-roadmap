"""The problem catalog, and everything that reads problem source files: titles, statements, blank starting stubs.

The catalog is built from the real code: each T("name", ...) / P("name", ...) entry in 01_dsa/NN_*.py and 03_pyspark/NN_*.py is paired, in file order,
with the problem function whose docstring starts "Title — LC 88 · Easy" (PySpark: "Title · Easy"). SQL questions come from sql_problems.sql.
"""
import ast
import json
import re
from functools import lru_cache

import config as C
import pyspark_docs

_HEAD = re.compile(r"^(.+?)(?: — LC (\d+))? · (\w+)\s*$")
_SECTION = re.compile(r"^(Task|Input|Output|Example|Constraints|Target|Edge cases)\.\s*", re.M)
_TESTS = {"DSA": re.compile(r'T\("([^"]+)"'), "PySpark": re.compile(r'P\("([^"]+)"')}
_MARK = re.compile(r"@(review|hard)\b(?:[ \t]+(\d{4}-\d{2}-\d{2}))?")
_SQL_MARK = re.compile(r"^--@Q\d+\s*$")
_SQL_Q = re.compile(r"^--@Q(\d+)\s*\n--\s*\[([^\]]+)\]\s*(.*)$", re.M)


# ---------------------------------------------------------------- small AST helpers
def norm(s):
    """Compare code ignoring newline style and trailing whitespace."""
    return "\n".join(l.rstrip() for l in s.replace("\r\n", "\n").split("\n")).strip("\n")


def is_doc(node):
    return isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)


def top(tree, name):
    """The top-level def/class called `name`, or None."""
    return next((n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name == name), None)


# ---------------------------------------------------------------- catalog
def markers(lines, node):
    """Your marker comments in the block directly above a problem (decorators included):
         # @review              pin it to Today's queue until you delete the comment
         # @review 2026-12-20   put it in the queue on that date (sooner than the normal schedule, never later)
         # @hard                treat it as struggled-with (short 1/3/7/14/30-day schedule)
    -> {"review": None | "now" | "YYYY-MM-DD", "hard": bool}"""
    out, i = {"review": None, "hard": False}, min([node.lineno] + [d.lineno for d in node.decorator_list]) - 2
    while i >= 0 and lines[i].lstrip().startswith("#"):
        for tag, date in _MARK.findall(lines[i]):
            if tag == "hard":
                out["hard"] = True
            else:
                out["review"] = date or "now"
        i -= 1
    return out


def _problem_defs(tree, lines):
    """Problem functions/classes in file order. Helpers and wrappers have no 'Title · Difficulty' first docstring line."""
    out = []
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            doc = ast.get_docstring(n)
            m = _HEAD.match(doc.splitlines()[0].strip()) if doc else None
            if m:
                out.append({"func": n.name, "title": m.group(1), "lc": m.group(2) or "", "diff": m.group(3), "marks": markers(lines, n)})
    return out


def _file_items(py, kind):
    text = py.read_text(encoding="utf-8")
    names, defs = _TESTS[kind].findall(text), _problem_defs(ast.parse(text), text.split("\n"))
    set_name = py.stem[3:].replace("_", " ").title()
    set_name = f"PySpark: {set_name}" if kind == "PySpark" else set_name
    paired = len(defs) == len(names)
    items = []
    for i, name in enumerate(names):
        d = defs[i] if i < len(defs) else None
        func = d["func"] if d and paired else None
        items.append({"kind": kind, "file": py.name, "set": set_name, "name": name, "key": f"{py.name}::{name}", "func": func, "runnable": bool(func),
                      "marks": d["marks"] if d and paired else None,
                      "title": d["title"] if d else name, "lc": d["lc"] if d else "", "diff": d["diff"] if d else "?"})
    return items


def _sql_items():
    f = C.SQL / "sql_problems.sql"
    text = f.read_text(encoding="utf-8") if f.exists() else ""
    items = []
    for m in _SQL_Q.finditer(text):
        tag = m.group(2).lower()
        diff = "Easy" if tag.startswith("easy") else "Medium" if tag.startswith("med") else "Hard"
        items.append({"kind": "SQL", "file": "02_sql", "set": "SQL", "name": f"Q{m.group(1)}", "key": f"02_sql::Q{m.group(1)}", "func": None, "runnable": True,
                      "title": m.group(3).strip()[:90], "lc": "", "diff": diff})
    return items


def _json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def de_relevance(kind):
    """{problem name: (rank, tier)} for one kind, from <its folder>/de_relevance.json: 1 = most useful to a data engineer. Each kind is ranked on its own."""
    out = {}
    folder = {"DSA": "01_dsa", "SQL": "02_sql", "PySpark": "03_pyspark"}[kind]
    for tier in _json(C.ROOT / folder / "de_relevance.json", {"tiers": []})["tiers"]:
        for name in tier["problems"]:
            out[name] = (len(out) + 1, tier["name"])
    return out


@lru_cache(maxsize=2)
def _build(signature):
    """Parsing ~20 files per request is wasteful, so the catalog is rebuilt only when a source file changes (`signature` = their mtimes)."""
    items = []
    for base, kind in ((C.DSA, "DSA"), (C.PYS, "PySpark")):
        for py in sorted(base.glob("[0-9][0-9]_*.py")):
            items += _file_items(py, kind)
    items += _sql_items()
    links = {**_json(C.ROOT / "01_dsa" / "links.json", {}), **_json(C.ROOT / "02_sql" / "links.json", {})}
    ranks = {kind: de_relevance(kind) for kind in ("DSA", "SQL", "PySpark")}
    for it in items:
        it["link"] = links.get(it["key"], "")
        it["de_rank"], it["de_tier"] = ranks[it["kind"]].get(it["name"], (None, ""))
        it["de_total"] = len(ranks[it["kind"]])
    return items


def catalog():
    """All problems as fresh dicts (callers add fields to them)."""
    files = sorted(C.DSA.glob("[0-9][0-9]_*.py")) + sorted(C.PYS.glob("[0-9][0-9]_*.py")) + [C.SQL / "sql_problems.sql"]
    signature = tuple((p.name, p.stat().st_mtime_ns) for p in files if p.exists())
    return [dict(it) for it in _build(signature)]


def find(key):
    """One runnable problem (DSA, PySpark or SQL) by its 'file::name' key, or None."""
    return next((it for it in catalog() if it["key"] == key and it["runnable"]), None)


def path_of(it):
    """The file that holds the problem's code (SQL: the one file with every answer)."""
    return {"DSA": C.DSA, "PySpark": C.PYS}.get(it["kind"], C.SQL) / (it["file"] if it["kind"] != "SQL" else "sql_problems.sql")


# ---------------------------------------------------------------- problem source
def read_source(it):
    """-> (text, lines, tree, node of the problem's function/class). Newlines are normalised to \\n. Python problems only."""
    text = path_of(it).read_text(encoding="utf-8")
    tree = ast.parse(text)
    return text, text.split("\n"), tree, top(tree, it["func"])


def sql_block(it):
    """-> (lines, start, lead, end) for one SQL question in sql_problems.sql: lines[start] is its `--@Qn` marker, lines[start+1:lead] the statement
    (the run of comment lines under it), lines[lead:end] your answer (and the blank lines after it)."""
    lines = path_of(it).read_text(encoding="utf-8").split("\n")
    start = next(i for i, l in enumerate(lines) if l.strip() == f"--@{it['name']}")
    end = next((i for i in range(start + 1, len(lines)) if _SQL_MARK.match(lines[i].strip())), len(lines))
    lead = start + 1
    while lead < end and lines[lead].lstrip().startswith("--"):
        lead += 1
    return lines, start, lead, end


def sql_answer(it):
    lines, _, lead, end = sql_block(it)
    return "\n".join(lines[lead:end]).strip("\n")


def reference(it):
    """The handbook technique notes for this problem's DSA file: [{title, markdown}] (see config.HANDBOOK_TOPICS)."""
    out = []
    for topic in C.HANDBOOK_TOPICS.get(it["file"], []):
        f = C.HANDBOOK / f"{topic}.md"
        if f.exists():
            head, _, body = f.read_text(encoding="utf-8").partition("\n")
            out.append({"title": head.lstrip("# ").strip(), "markdown": body.strip()})
    return out


def _sql_value(raw):
    raw = raw.strip()
    if raw.upper() == "NULL":
        return None
    try:
        return int(raw)
    except ValueError:
        try:
            return float(raw)
        except ValueError:
            return raw


def _sql_rows(values):
    """`(1,'a'),(2,NULL)` -> [[1, 'a'], [2, None]]  (quoted text keeps its quotes out; '' inside text is one quote)."""
    rows, row, cur, i = [], None, None, 0
    while i < len(values):
        c = values[i]
        if c == "'" and row is not None:
            j, text = i + 1, ""
            while j < len(values):
                if values[j] == "'":
                    if values[j + 1:j + 2] == "'":
                        text, j = text + "'", j + 2
                        continue
                    break
                text, j = text + values[j], j + 1
            cur, i = ("text", text), j + 1
            continue
        if c == "(" and row is None:
            row, cur = [], None
        elif c in ",)" and row is not None:
            if cur is not None:
                row.append(cur[1] if isinstance(cur, tuple) else _sql_value(cur))
            cur = None
            if c == ")":
                rows.append(row)
                row = None
        elif row is not None and not c.isspace():
            cur = (cur or "") + c
        i += 1
    return rows


def sql_tables():
    """The practice database as the SQL page shows it: [{name, columns: [{name, type, key}], rows}] read from 02_sql/setup.sql."""
    setup = (C.SQL / "setup.sql").read_text(encoding="utf-8")
    data = {m.group(1): _sql_rows(m.group(2)) for m in re.finditer(r"INSERT INTO (\w+) VALUES(.*?);", setup, re.S)}
    out = []
    for m in re.finditer(r"CREATE TABLE (\w+) \((.*?)\);", setup, re.S):
        cols = []
        for part in m.group(2).split(","):
            bits = part.split()
            if len(bits) >= 2:
                cols.append({"name": bits[0], "type": bits[1].upper(), "key": "PRIMARY KEY" in part.upper()})
        out.append({"name": m.group(1), "columns": cols, "rows": data.get(m.group(1), [])})
    return out


def _tables_for(it, statement):
    """The tables a question names on its 'Tables:' line, or in guide.json. All of them when neither says."""
    wanted = [n.strip() for line in statement if line.startswith("Tables:") for n in line[7:].rstrip(".").split(",")]
    if not wanted:
        guide = C.SQL / "guide.json"
        wanted = next((q["tables"] for q in json.loads(guide.read_text(encoding="utf-8")) if f"Q{q['n']}" == it["name"]), []) if guide.exists() else []
    every = sql_tables()
    return [t for t in every if t["name"] in wanted] or every


def detail(it):
    """What the practice page needs besides live stats: statement sections, the code currently in your file, the blank starting text,
    the imports already in the file, and (SQL) the table definitions. None if the problem can't be found in its file."""
    if it["kind"] == "SQL":
        lines, start, lead, _ = sql_block(it)
        texts = [re.sub(r"^--\s?", "", l).strip() for l in lines[start + 1:lead]]
        first = re.sub(r"^\[[^\]]+\]\s*", "", texts[0]) if texts else ""
        return {"sections": [{"label": "Task", "text": first}] + [{"label": "", "text": t} for t in texts[1:] if t],
                "source": sql_answer(it), "stub": "", "imports": [], "tables": _tables_for(it, texts), "reference": [], "docs": None}
    text, lines, tree, node = read_source(it)
    if node is None:
        return None
    return {"sections": sections(ast.get_docstring(node) or ""), "source": function_source(lines, node), "stub": stub(node, lines),
            "imports": imports_of(text, tree), "tables": [], "reference": reference(it),
            "docs": pyspark_docs.for_problem(it["key"]) if it["kind"] == "PySpark" else None}


def function_source(lines, node):
    return "\n".join(lines[node.lineno - 1:node.end_lineno])


def imports_of(text, tree):
    return [ast.get_source_segment(text, n) for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]


def sections(doc):
    """Docstring -> [{label, text}] for Task / Example / Constraints / Target / Edge cases (continuation lines folded into one line)."""
    body = "\n".join(doc.splitlines()[1:])
    parts = _SECTION.split(body)
    return [{"label": parts[i], "text": " ".join(parts[i + 1].split())} for i in range(1, len(parts) - 1, 2)] or [{"label": "", "text": " ".join(body.split())}]


def _stub_def(node, lines, indent):
    """def line(s) + docstring + `raise NotImplementedError`: the problem as it looked before it was solved."""
    first = node.body[0]
    head = lines[node.lineno - 1:first.lineno - 1] + [lines[first.lineno - 1][:first.col_offset].rstrip()]   # last item: text before the body on the same line
    head = [l for l in head if l.strip()]
    if is_doc(first):
        head += lines[first.lineno - 1:first.end_lineno]
    return head + [indent + "    raise NotImplementedError"]


def stub(node, lines):
    """Blank starting point for the editor. A class keeps its docstring and every method signature (the bodies become NotImplementedError)."""
    if isinstance(node, ast.FunctionDef):
        return "\n".join(_stub_def(node, lines, ""))
    out = _stub_def(node, lines, "")[:-1]                                   # header + docstring, without the raise line
    for method in node.body:
        if isinstance(method, ast.FunctionDef):
            out += [""] + _stub_def(method, lines, "    ")
    return "\n".join(out)
