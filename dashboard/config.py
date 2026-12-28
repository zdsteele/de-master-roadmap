"""Paths and tunable constants for the dashboard."""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # dashboard/ lives at the project root

sys.path.insert(0, str(ROOT / "tools"))
import workspace  # noqa: E402

PROFILE = os.environ.get("DE_PROFILE") or workspace.current()    # set by start.py
if not PROFILE:
    sys.exit("No profile yet. Start the dashboard with:  python start.py")
HOME = workspace.PROFILES / PROFILE                    # this user's copy of the practice files and progress
DSA = HOME / "01_dsa"
SQL = HOME / "02_sql"
PYS = HOME / "03_pyspark"
CLUSTER = ROOT / "05_lakehouse" / "stage1_cluster"

sys.path.insert(0, str(HOME / "tools"))                # the profile's copy of progress_db, so its database is the profile's
PROGRESS = HOME / ".progress"                          # progress.db lives here (path set in tools/progress_db.py)
INBOXES = [PROGRESS / "log.jsonl", PYS / ".progress" / "log.jsonl"]    # text logs imported into the database: the PySpark harness (inside Docker) writes the second

HANDBOOK = ROOT / "00_theory" / "handbook"            # technique notes from the Tech Interview Handbook (python tools/fetch_handbook.py)
HANDBOOK_TOPICS = {                                    # which notes show on the practice page of each DSA file
    "01_arrays_strings.py": ["array", "string", "interval"], "03_two_pointers.py": ["array"], "05_linked_lists.py": ["linked-list"],
    "06_binary_search.py": ["sorting-searching"], "07_sliding_window.py": ["array", "string"], "08_trees.py": ["tree", "trie"], "09_heaps.py": ["heap"],
    "10_backtracking.py": ["recursion"], "11_graphs.py": ["graph"], "12_dynamic_programming.py": ["dynamic-programming"],
    "13_bit_manipulation.py": ["binary"], "14_matrix.py": ["matrix"],
}

PORT = 5055
REVIEW_DAYS = [7, 30]                                  # solved cleanly: days until each review (see EASY_DAYS for the ones you rate 'easy for me')
HARD_DAYS = [1, 3, 7, 14, 30]                          # problems you struggled with
REVIEW_CAP = 5                                         # most reviews offered in one day (about 25 minutes); the rest wait
DAILY_NEW = {"DSA": 3, "SQL": 3, "PySpark": 3}          # new problems to first-solve each day, per kind (shown in Today's queue)
SPILL_TO = "DSA"                                       # when a kind has fewer unsolved problems than its goal, the rest of its goal moves to this kind
BONUS_SHOWN = 5                                        # once today's goal is reached, the queue offers this many bonus problems to pick from
CHALLENGE_DIFFS = ("Hard",)                            # these never appear in the daily "Next up" queue; they sit in the separate "Feeling like a challenge?" pool
CHALLENGE_SHOWN = 3                                    # how many of that pool the front page offers at a time
_SETTINGS = json.loads((HOME / "settings.json").read_text(encoding="utf-8")) if (HOME / "settings.json").is_file() else {}
AWAY = _SETTINGS.get("away", [])   # trips / holidays as [first day, last day] in profiles/<name>/settings.json: these never break the streak
EASY_DAYS = [90, 180, 365]                             # problems you rated 'easy for me' (counted from the day you rated it); mastered ones get no reviews
SPARK_CONTAINER = "spark-master"                        # the container the PySpark runs go through (docker compose up -d spark-master)
SPARK_HARNESS_DIR = f"/opt/profiles/{PROFILE}/03_pyspark"   # where that container sees the profile's 03_pyspark/
RUN_TIMEOUT_SPARK = 180                                # seconds: Spark needs ~20 s just to start
RUN_TIMEOUT_SQL = 30
COMPOSE_TIMEOUT = 120                                  # seconds a Run waits for `docker compose up -d` when Postgres (SQL) or spark-master (PySpark) is down; a first-ever start also pulls the image
RUN_TIMEOUT_BENCH = 100                               # the Complexity button measures many input sizes (bench.py has its own time budgets inside this)
RUN_TIMEOUT = 10                                       # seconds before a practice-page Run is killed (infinite loop)
