"""The dashboard's data layer: everything is in the SQLite file .progress/progress.db (schema and connection helper: tools/progress_db.py).

Runs come from the harnesses (they write the database directly) and from text inboxes (`ingest`); ratings, flags, review pins, practice-page attempts and
Save backups are written here. Nothing is kept in JSON files.
"""
import datetime as dt
import json
import logging

import config as C
from progress_db import db, now


# ---------------------------------------------------------------- the run log
def _to_local(ts):
    """Rows from Docker (PySpark) carry an explicit UTC offset like '+00:00'; everything else is already local naive time.
    Convert the former so all rows share one timeline."""
    if len(ts) > 19 and (ts.endswith("Z") or ts[19] in "+-"):
        return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().replace(tzinfo=None).isoformat(timespec="seconds")
    return ts


def ingest():
    """Import new lines from the text inboxes (C.INBOXES) into `runs`. The PySpark harness runs inside Docker, where a shared SQLite file isn't safe, so it
    appends to a text file instead. Each inbox is read from where the last import stopped, complete lines only, inside one write transaction so two
    requests can never import the same line twice."""
    for path in C.INBOXES:
        added = 0
        key = f"offset:{path.relative_to(C.ROOT).as_posix()}"      # relative, so renaming the project folder changes nothing
        if not path.exists():
            continue
        with db() as con:
            con.execute("BEGIN IMMEDIATE")
            row = con.execute("SELECT v FROM meta WHERE k = ?", (key,)).fetchone()
            offset = int(row["v"]) if row else 0
            size = path.stat().st_size
            if size < offset:                                        # the file was replaced: start over
                offset = 0
            if size == offset:
                continue
            with path.open("rb") as f:
                f.seek(offset)
                chunk = f.read()
            used = chunk.rfind(b"\n") + 1
            for line in chunk[:used].decode("utf-8", "replace").splitlines():
                try:
                    r = json.loads(line)
                    con.execute("INSERT INTO runs (ts, file, name, status, mode) VALUES (?, ?, ?, ?, ?)",
                                (_to_local(r["ts"]), r["file"], r["name"], r["status"], r.get("mode", "")))
                    added += 1
                except (ValueError, KeyError, TypeError):
                    pass
            con.execute("INSERT OR REPLACE INTO meta (k, v) VALUES (?, ?)", (key, str(offset + used)))
        if added:                                                    # logged after the transaction closes (the log writes to the same database)
            logging.getLogger("dash.import").info("imported %d run(s) from %s", added, path.relative_to(C.ROOT))


def read_log(it=None):
    """Run rows, oldest first: {ts, file, name, status, mode}. Pass a problem to get only its rows."""
    ingest()
    sql, args = "SELECT ts, file, name, status, mode FROM runs", ()
    if it:
        sql, args = sql + " WHERE file = ? AND name = ?", (it["file"], it["name"])
    with db() as con:
        return [dict(r) for r in con.execute(sql + " ORDER BY ts, id", args)]


def recent_runs(q="", limit=300):
    """The newest `limit` run rows (every test run, from every harness and the Run button), optionally only those matching `q`."""
    like = f"%{q}%"
    with db() as con:
        return [dict(r) for r in con.execute("SELECT ts, file, name, status, mode FROM runs WHERE file LIKE ? OR name LIKE ? OR status LIKE ? OR mode LIKE ? "
                                             "ORDER BY id DESC LIMIT ?", (like, like, like, like, limit))]


def app_log(level="INFO", q="", limit=300):
    """The newest `limit` app events at `level` or worse, optionally only those whose text or source matches `q`."""
    order = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    levels = order[order.index(level):] if level in order else order
    like = f"%{q}%"
    with db() as con:
        return [dict(r) for r in con.execute(f"SELECT id, ts, level, source, message FROM app_log WHERE level IN ({','.join('?' * len(levels))}) "
                                             "AND (message LIKE ? OR source LIKE ?) ORDER BY id DESC LIMIT ?", (*levels, like, like, limit))]


# ---------------------------------------------------------------- ratings, flags, review pins
def ratings():
    with db() as con:
        return {r["key"]: {"rating": r["rating"], "ts": r["ts"]} for r in con.execute("SELECT * FROM ratings")}


def flags():
    with db() as con:
        return {r["key"]: {"flag": bool(r["flag"]), "note": r["note"], "ts": r["ts"]} for r in con.execute("SELECT * FROM flags")}


def pins():
    with db() as con:
        return {r["key"]: {"seen": r["seen"], "dismissed": bool(r["dismissed"])} for r in con.execute("SELECT * FROM pins")}


def mastered():
    with db() as con:
        return {r["key"]: r["ts"] for r in con.execute("SELECT key, ts FROM mastered")}


def set_mastered(key, on):
    """'I know this one cold': no more reviews. Turning it off returns it to the normal schedule."""
    with db() as con:
        if on:
            con.execute("INSERT OR REPLACE INTO mastered (key, ts) VALUES (?, ?)", (key, now()))
        else:
            con.execute("DELETE FROM mastered WHERE key = ?", (key,))


def liked():
    with db() as con:
        return {r["key"] for r in con.execute("SELECT key FROM liked")}


def set_liked(key, on):
    """The star: keep a problem in your favorites. It changes nothing about reviews."""
    with db() as con:
        if on:
            con.execute("INSERT OR IGNORE INTO liked (key, ts) VALUES (?, ?)", (key, now()))
        else:
            con.execute("DELETE FROM liked WHERE key = ?", (key,))


def set_rating(key, rating):
    """1 = peeked at the answer, 2 = needed a hint, 3 = solved alone, 4 = easy for me (rare reviews), 0 = clear."""
    with db() as con:
        if rating:
            con.execute("INSERT OR REPLACE INTO ratings (key, rating, ts) VALUES (?, ?, ?)", (key, rating, now()))
        else:
            con.execute("DELETE FROM ratings WHERE key = ?", (key,))


def set_flag(key, hard=None, note=None):
    """'Gave me a hard time' flag and/or a note about what went wrong. A row with neither is removed."""
    with db() as con:
        row = con.execute("SELECT flag, note FROM flags WHERE key = ?", (key,)).fetchone()
        flag, text = (bool(row["flag"]), row["note"]) if row else (False, "")
        flag = bool(hard) if hard is not None else flag
        text = str(note)[:500].strip() if note is not None else text
        if flag or text:
            con.execute("INSERT OR REPLACE INTO flags (key, flag, note, ts) VALUES (?, ?, ?, ?)", (key, flag, text, now()))
        else:
            con.execute("DELETE FROM flags WHERE key = ?", (key,))


def sync_pins(keys):
    """`keys` = problems that carry a '# @review' comment right now. Remember when each was first seen (a solve after that clears the pin); forget
    problems whose comment is gone, so deleting and re-adding it starts a fresh pin. -> {key: {seen, dismissed}}"""
    with db() as con:
        con.execute("BEGIN IMMEDIATE")
        known = {r["key"] for r in con.execute("SELECT key FROM pins")}
        for k in set(keys) - known:
            con.execute("INSERT INTO pins (key, seen) VALUES (?, ?)", (k, now()))
        for k in known - set(keys):
            con.execute("DELETE FROM pins WHERE key = ?", (k,))
    return pins()


def dismiss_pin(key):
    with db() as con:
        con.execute("INSERT INTO pins (key, seen, dismissed) VALUES (?, ?, 1) ON CONFLICT(key) DO UPDATE SET dismissed = 1", (key, now()))


# ---------------------------------------------------------------- attempts and backups (kept apart from your problem files)
def _same(a, b):
    return a.replace("\r\n", "\n").strip() == b.replace("\r\n", "\n").strip()


def list_attempts(it, limit=10):
    """[{id, ts, status}] newest first."""
    with db() as con:
        return [dict(r) for r in con.execute("SELECT id, ts, status FROM attempts WHERE key = ? ORDER BY id DESC LIMIT ?", (it["key"], limit))]


def read_attempt(it, attempt_id):
    if not str(attempt_id).isdigit():
        return None
    with db() as con:
        row = con.execute("SELECT code FROM attempts WHERE key = ? AND id = ?", (it["key"], int(attempt_id))).fetchone()
    return row["code"] if row else None


def save_attempt(it, code, status):
    """Store one run. Same code with the same result as the latest attempt isn't stored twice."""
    with db() as con:
        con.execute("BEGIN IMMEDIATE")
        last = con.execute("SELECT status, code FROM attempts WHERE key = ? ORDER BY id DESC LIMIT 1", (it["key"],)).fetchone()
        if not (last and last["status"] == status and _same(last["code"], code)):
            con.execute("INSERT INTO attempts (key, ts, status, code) VALUES (?, ?, ?, ?)", (it["key"], now(), status, code))


def save_backup(it, code):
    """Keep the version of a problem that the Save button is about to replace, so nothing is ever lost."""
    with db() as con:
        con.execute("INSERT INTO backups (key, ts, code) VALUES (?, ?, ?)", (it["key"], now(), code))
