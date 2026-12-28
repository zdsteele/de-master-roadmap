"""Keeps ONE Spark session alive for the dashboard's "Spark playground" page, so every run shows up in the same Spark UI (http://localhost:4060).

The dashboard writes data/play_control/request.json {id, code}; this runs the code and writes response.json {id, ok, output, run}.
"""
import contextlib
import io
import json
import os
import sys
import time
import traceback

from delta.tables import DeltaTable
from pyspark.sql import Window, functions as F

from common import get_spark

CONTROL = "/data/play_control"
os.makedirs(CONTROL, exist_ok=True)
spark = get_spark("spark-playground")


def read(name):
    try:
        with open(f"{CONTROL}/{name}") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


runs = 0
while True:
    request, done = read("request.json"), read("response.json")
    if request and request.get("id") != done.get("id"):
        runs += 1
        out, ok = io.StringIO(), True
        spark.sparkContext.setJobDescription(f"RUN {runs}")
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                exec(compile(request["code"], "playground.py", "exec"), {"__name__": "__main__", "spark": spark, "F": F, "Window": Window, "DeltaTable": DeltaTable})
            except SystemExit as e:
                print("exit:", e)
            except BaseException as e:                       # show your mistake, starting at your own line, and keep the session alive
                ok = False
                line = [f.lineno for f in traceback.extract_tb(e.__traceback__) if f.filename == "playground.py"]
                where = f"line {line[-1]}" if line else f"line {getattr(e, 'lineno', '?')}"
                print(f"Error on {where}:")
                print("".join(traceback.format_exception_only(type(e), e)).strip()[:3000])
        stopped = spark.sparkContext._jsc is None            # your code called spark.stop()
        with open(f"{CONTROL}/response.tmp", "w") as f:
            json.dump({"id": request["id"], "ok": ok, "run": runs, "output": out.getvalue()[-20000:]}, f)
        for attempt in range(50):            # Windows may briefly refuse while the dashboard is reading the old answer
            try:
                os.replace(f"{CONTROL}/response.tmp", f"{CONTROL}/response.json")
                break
            except OSError:
                time.sleep(0.1)
        if stopped:
            sys.exit(0)                      # the next Run starts a fresh session
    time.sleep(0.3)
