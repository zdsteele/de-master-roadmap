"""The progress database: ONE SQLite file, .progress/progress.db, shared by the dashboard and the test harnesses (stdlib only, nothing to install).

    runs      every test run: when, which problem, PASS/FAIL/TODO, how it was started    (written by 01_dsa/harness.py, 02_sql/run_sql.py, the dashboard)
    ratings   how a solve went (1 peeked, 2 hint, 3 alone, 4 easy for me)
    flags     'this one gave me a hard time' + your note
    mastered  problems you marked as mastered (when), reviewed on a much longer schedule
    liked     your favorite problems (the star)
    pins      when the dashboard first saw each '# @review' comment, and whether you dismissed it
    attempts  every run from the practice page (the code you ran)
    backups   what the Save button replaced
    meta      bookkeeping (how far the dashboard has read each text inbox)
    app_log   the dashboard's own event log (shown at /logs)

WAL mode lets a terminal run and the dashboard use the file at the same time. The PySpark harness runs inside Docker, where sharing a SQLite file over a
volume mount is not safe, so it keeps appending to a text outbox that the dashboard imports (see store.ingest).
"""
import contextlib
import datetime
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / ".progress" / "progress.db"
VERSION = 4                                      # bump when _SCHEMA gains a table (every statement is IF NOT EXISTS, so it is simply re-run)

_SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (id INTEGER PRIMARY KEY, ts TEXT NOT NULL, file TEXT NOT NULL, name TEXT NOT NULL, status TEXT NOT NULL, mode TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS runs_problem ON runs (file, name, ts);
CREATE TABLE IF NOT EXISTS ratings (key TEXT PRIMARY KEY, rating INTEGER NOT NULL, ts TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS flags (key TEXT PRIMARY KEY, flag INTEGER NOT NULL DEFAULT 0, note TEXT NOT NULL DEFAULT '', ts TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS mastered (key TEXT PRIMARY KEY, ts TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS liked (key TEXT PRIMARY KEY, ts TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS pins (key TEXT PRIMARY KEY, seen TEXT NOT NULL, dismissed INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS attempts (id INTEGER PRIMARY KEY, key TEXT NOT NULL, ts TEXT NOT NULL, status TEXT NOT NULL, code TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS attempts_key ON attempts (key, id);
CREATE TABLE IF NOT EXISTS backups (id INTEGER PRIMARY KEY, key TEXT NOT NULL, ts TEXT NOT NULL, code TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS app_log (id INTEGER PRIMARY KEY, ts TEXT NOT NULL, level TEXT NOT NULL, source TEXT NOT NULL, message TEXT NOT NULL);
"""


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


@contextlib.contextmanager
def db():
    """A connection that commits on success, rolls back on error and always closes. Creates the file and tables the first time."""
    DB.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(DB, timeout=10)
    con.row_factory = sqlite3.Row
    try:
        if con.execute("PRAGMA user_version").fetchone()[0] < VERSION:
            con.execute("PRAGMA journal_mode=WAL")
            con.executescript(_SCHEMA)
            con.execute(f"PRAGMA user_version={VERSION}")
        with con:
            yield con
    finally:
        con.close()


def log_run(file, name, status, mode):
    """One test result. Harnesses call this; it must never break a test run, so callers wrap it in try/except."""
    with db() as con:
        con.execute("INSERT INTO runs (ts, file, name, status, mode) VALUES (?, ?, ?, ?, ?)", (now(), file, name, status, mode))
