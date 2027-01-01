"""Keeps ONE Spark session alive for the "Watch a table change" page, so every step shows up in the same Spark UI (http://localhost:4050).

The dashboard writes data/walk_control/request.json; this runs walk.py for that step and writes response.json.
"""
import contextlib
import io
import json
import os
import runpy
import sys
import time
import traceback

from common import get_spark

CONTROL = "/data/walk_control"
os.environ["WALK_KEEP_ALIVE"] = "1"          # tells walk.py not to stop the session when it finishes
os.makedirs(CONTROL, exist_ok=True)
spark = get_spark("watch-a-table-change")


def read(name):
    try:
        with open(f"{CONTROL}/{name}") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


while True:
    request, done = read("request.json"), read("response.json")
    if request and request.get("id") != done.get("id"):
        out, ok = io.StringIO(), True
        sys.argv = ["walk.py", str(request["step"]), request["folder"]]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                if request["step"] == 1:     # the table is about to be recreated: forget what Delta remembers about the old one
                    spark._jvm.org.apache.spark.sql.delta.DeltaLog.clearCache()
                runpy.run_path("/opt/work/walk.py", run_name="__main__")
            except SystemExit as e:
                ok = False
                print(e)
            except Exception:
                ok = False
                traceback.print_exc()
        with open(f"{CONTROL}/response.tmp", "w") as f:
            json.dump({"id": request["id"], "ok": ok, "output": out.getvalue()[-6000:]}, f)
        for attempt in range(50):            # Windows may briefly refuse while the dashboard is reading the old answer
            try:
                os.replace(f"{CONTROL}/response.tmp", f"{CONTROL}/response.json")
                break
            except OSError:
                time.sleep(0.1)
    time.sleep(0.3)
