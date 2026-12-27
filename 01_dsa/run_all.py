"""Run every problem set and print one summary line per file.   python run_all.py"""
import re
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
tot = [0, 0, 0]
for f in sorted(here.glob("[0-9][0-9]_*.py")):
    out = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, cwd=here).stdout
    m = re.search(r"(\d+) passed, (\d+) failed, (\d+) todo", out)
    p, b, t = map(int, m.groups()) if m else (0, 0, 0)
    tot = [tot[0] + p, tot[1] + b, tot[2] + t]
    print(f"{f.name:<32} pass {p:>3}  fail {b:>3}  todo {t:>3}")
print(f"{'TOTAL':<32} pass {tot[0]:>3}  fail {tot[1]:>3}  todo {tot[2]:>3}")
