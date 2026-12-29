"""Per-user workspaces: profiles/<name>/ is a private copy of the practice folders and the progress database.

The folders at the project root are the blank starters. A profile gets its own copy, laid out the same way (tools/, 01_dsa/, 02_sql/,
03_pyspark/, .progress/), so the test harnesses work unchanged inside it. Files that hold your answers are copied once and never overwritten;
everything else (harnesses, reference data) is refreshed from the starters each time, so fixes reach existing profiles.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILES = ROOT / "profiles"
CURRENT = PROFILES / ".current"
FOLDERS = ("tools", "01_dsa", "02_sql", "03_pyspark")
_ANSWERS = re.compile(r"^(01_dsa/\d\d_.*\.py|03_pyspark/\d\d_.*\.py|01_dsa/.*\.ipynb|02_sql/sql_problems\.sql)$")
_NAME = re.compile(r"^[a-z0-9][a-z0-9_-]{0,31}$")


def clean_name(name):
    name = name.strip().lower()
    if not _NAME.match(name):
        raise ValueError("Use 1-32 letters, digits, '-' or '_' (starting with a letter or digit).")
    return name


def existing():
    return sorted(p.name for p in PROFILES.iterdir() if p.is_dir()) if PROFILES.is_dir() else []


def current():
    return CURRENT.read_text(encoding="utf-8").strip() if CURRENT.is_file() else ""


def _add_new_questions(source, target):
    """Append the questions the starter has and this profile's file does not. Nothing already there is changed."""
    blocks = re.split(r"(?m)^(?=--@Q\d+\s*$)", source.read_text(encoding="utf-8"))
    have = target.read_text(encoding="utf-8")
    new = [b for b in blocks if b.startswith("--@Q") and not re.search(rf"(?m)^{b.split()[0]}\s*$", have)]
    if new:
        with target.open("a", encoding="utf-8") as out:
            out.write("\n\n" + "".join(new))


def open_profile(name):
    """Create the profile if needed, refresh its shared files, and remember it as the current one."""
    name = clean_name(name)
    home = PROFILES / name
    for folder in FOLDERS:
        for source in (ROOT / folder).rglob("*"):
            relative = source.relative_to(ROOT)
            if not source.is_file() or {"__pycache__", ".progress"} & set(relative.parts):
                continue
            target = home / relative
            if target.exists() and _ANSWERS.match(relative.as_posix()):
                if relative.as_posix() == "02_sql/sql_problems.sql":
                    _add_new_questions(source, target)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    for folder in (home / ".progress", home / "03_pyspark" / ".progress"):
        folder.mkdir(parents=True, exist_ok=True)
    CURRENT.write_text(name, encoding="utf-8")
    return home
