"""The dashboard's own event log: what it ran, saved, refused or crashed on. Kept in the progress database (table app_log) and shown at /logs;
it also prints to the terminal. Only the newest few thousand events are kept."""
import logging
import traceback

import config  # noqa: F401  (puts tools/ on sys.path so progress_db can be imported)
from progress_db import db, now

_KEEP = 5000


class _DbHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.count = 0

    def emit(self, record):
        try:
            text = record.getMessage()
            if record.exc_info:
                text += "\n" + "".join(traceback.format_exception(*record.exc_info)).rstrip()
            with db() as con:
                con.execute("INSERT INTO app_log (ts, level, source, message) VALUES (?, ?, ?, ?)", (now(), record.levelname, record.name.replace("dash.", ""), text))
                self.count += 1
                if self.count % 200 == 0:
                    con.execute("DELETE FROM app_log WHERE id <= (SELECT MAX(id) FROM app_log) - ?", (_KEEP,))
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
    return root
