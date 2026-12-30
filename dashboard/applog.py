"""The dashboard's own event log: what it ran, saved, refused or crashed on. Kept in the progress database (table app_log) and shown at /logs;
it also prints to the terminal.

Logs are kept for one week: older events, and older Spark UI history, are deleted when the app starts and once a day while it runs. Your test runs,
saved attempts and ratings are your progress, not logs, and are never touched."""
import datetime as dt
import logging
import shutil
import time
import traceback

import config as C                  # also puts tools/ on sys.path so progress_db can be imported
from progress_db import db, now

KEEP_DAYS = 7
SPARK_EVENTS = C.CLUSTER / "data" / "spark-events"


def prune(events=SPARK_EVENTS):
    """Delete log entries and Spark UI history older than KEEP_DAYS."""
    cutoff = dt.datetime.now() - dt.timedelta(days=KEEP_DAYS)
    with db() as con:
        con.execute("DELETE FROM app_log WHERE ts < ?", (cutoff.isoformat(timespec="seconds"),))
    for run in events.iterdir() if events.is_dir() else []:
        try:
            newest = max(p.stat().st_mtime for p in [run, *run.rglob("*")])        # a run still being written is new
            if newest < cutoff.timestamp():
                shutil.rmtree(run) if run.is_dir() else run.unlink()
        except OSError:
            pass                                                     # in use: it goes next time


class _DbHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.pruned = time.time()

    def emit(self, record):
        try:
            text = record.getMessage()
            if record.exc_info:
                text += "\n" + "".join(traceback.format_exception(*record.exc_info)).rstrip()
            with db() as con:
                con.execute("INSERT INTO app_log (ts, level, source, message) VALUES (?, ?, ?, ?)", (now(), record.levelname, record.name.replace("dash.", ""), text))
            if time.time() - self.pruned > 86400:
                self.pruned = time.time()
                prune()
        except Exception:
            pass                                                     # logging must never break the app


def setup():
    """Attach the database + terminal handlers to the 'dash' logger (once). Use logging.getLogger("dash.<area>") anywhere."""
    root = logging.getLogger("dash")
    if not root.handlers:
        root.setLevel(logging.INFO)
        root.propagate = False
        root.addHandler(_DbHandler())
        console = logging.StreamHandler()
        console.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s", "%H:%M:%S"))
        root.addHandler(console)
        try:
            prune()
        except Exception:
            root.exception("could not delete old logs")
    return root
