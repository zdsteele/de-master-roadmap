"""Build a shareable zip without anyone's profile, history or generated data:  python tools/package.py"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"secrets", "profiles", ".progress", "__pycache__", ".venv", "dist", ".git"}
SKIP_PREFIXES = ("05_lakehouse/stage1_cluster/data/", "books/delta_lake_definitive_guide/notes/",
                 "books/delta_lake_definitive_guide/my_work/")

out = ROOT / "dist" / "de-master-roadmap.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if path.is_file() and not SKIP_DIRS & set(relative.parts) and not relative.as_posix().startswith(SKIP_PREFIXES):
            archive.write(path, f"de-master-roadmap/{relative.as_posix()}")
    print(f"{out}  ({len(archive.namelist())} files)")
