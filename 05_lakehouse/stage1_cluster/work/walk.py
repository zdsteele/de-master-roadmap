"""One Delta operation per run, so you can watch the files change.  Used by the dashboard page "Watch a table change".

  spark-submit walk.py N        (N = 1..9, in order; 1 starts over)
Each run appends what happened (files, their rows, the log entry) to /data/walk/history.json.
"""
import glob
import json
import os
import shutil
import sys

from delta.tables import DeltaTable
from pyspark.sql import functions as F

from common import get_spark

ROOT = "/data/" + (sys.argv[2] if len(sys.argv) > 2 else "walk")
T = f"{ROOT}/customers"
HISTORY = f"{ROOT}/history.json"

step = int(sys.argv[1])
history = [] if step == 1 else json.load(open(HISTORY))
if step != len(history) + 1:
    sys.exit(f"Do the buttons in order: the next one is {len(history) + 1}.")
if step == 1:
    shutil.rmtree(ROOT, ignore_errors=True)

# formatCheck off: lets us peek inside single parquet files. retention check off: lets step 9 VACUUM a scratch table right away.
spark = get_spark("walk", **{"spark.databricks.delta.formatCheck.enabled": "false",
                             "spark.databricks.delta.retentionDurationCheck.enabled": "false"})


spark.sparkContext.setJobDescription(f"STEP {step}: your operation")       # the label shown in the Spark UI
answer = ""
if step == 1:
    df = (spark.range(0, 10, 1, 3)    # ids 0 to 9, split 3 ways, so 3 files
        .withColumn("name", F.concat(F.lit("c"), F.col("id").cast("string")))
        .withColumn("plan", F.lit("free")))
    df.write.format("delta").mode("overwrite").save(T)
elif step == 2:
    df = (spark.range(10, 20, 1, 3)    # ids 10 to 19, again split 3 ways
        .withColumn("name", F.concat(F.lit("c"), F.col("id").cast("string")))
        .withColumn("plan", F.lit("free")))
    df.write.format("delta").mode("append").save(T)
elif step == 3:
    # same as SQL:  UPDATE customers SET plan = 'pro' WHERE id < 5
    table = DeltaTable.forPath(spark, T)
    table.update(condition="id < 5", set={"plan": F.lit("pro")})
elif step == 4:
    # same as SQL:  DELETE FROM customers WHERE id >= 18
    table = DeltaTable.forPath(spark, T)
    table.delete("id >= 18")
elif step == 5:
    updates = spark.createDataFrame([(3, "c3-renamed", "enterprise"), (100, "new100", "free")], "id long, name string, plan string")
    table = DeltaTable.forPath(spark, T)
    (table.alias("t")
        .merge(updates.alias("s"), "t.id = s.id")
        .whenMatchedUpdateAll()          # same id: change the row
        .whenNotMatchedInsertAll()       # new id: add the row
        .execute())
elif step == 6:
    for i in (200, 201, 202):          # three separate writes of one row each
        df = (spark.range(i, i + 1, 1, 1)
            .withColumn("name", F.concat(F.lit("c"), F.col("id").cast("string")))
            .withColumn("plan", F.lit("free")))
        df.write.format("delta").mode("append").save(T)
elif step == 7:
    # same as SQL:  OPTIMIZE customers
    DeltaTable.forPath(spark, T).optimize().executeCompaction()
elif step == 8:
    old = spark.read.format("delta").option("versionAsOf", 1).load(T)
    pro = old.filter("plan = 'pro'").count()
    answer = f"Reading version 1: {old.count()} rows, {pro} on pro. The update never happened in this version."
elif step == 9:
    # same as SQL:  VACUUM customers RETAIN 0 HOURS      (never use 0 on a real table)
    DeltaTable.forPath(spark, T).vacuum(0)
    try:
        spark.read.format("delta").option("versionAsOf", 1).load(T).collect()
        answer = "Version 1 can still be read."
    except Exception:
        answer = "Reading version 1 now FAILS: VACUUM deleted the files it needs."


# ---------- what does the table look like now? ----------
spark.sparkContext.setJobDescription("IGNORE: the page reading the files to draw the cards")
live, commits = set(), []
for path in sorted(glob.glob(f"{T}/_delta_log/*.json")):
    version = int(os.path.basename(path).split(".")[0])
    operation, added, removed = "", [], []
    for line in open(path):
        entry = json.loads(line)
        if "add" in entry:
            live.add(entry["add"]["path"])
            added.append(entry["add"]["path"])
        elif "remove" in entry:
            live.discard(entry["remove"]["path"])
            removed.append(entry["remove"]["path"])
        elif "commitInfo" in entry:
            operation = entry["commitInfo"].get("operation", "")
    commits.append({"version": version, "operation": operation, "added": added, "removed": removed})

on_disk = sorted(os.path.basename(p) for p in glob.glob(f"{T}/*.parquet"))
inside = {name: [] for name in on_disk}
if on_disk:
    for r in sorted(spark.read.parquet(*[f"{T}/{n}" for n in on_disk]).withColumn("_f", F.input_file_name()).collect(), key=lambda r: r["id"]):
        inside[r["_f"].rsplit("/", 1)[-1]].append([r["id"], r["name"], r["plan"]])

before = history[-1]["files"] if history else []
was = {f["name"]: f for f in before}
seen = history[-1]["version"] if history else -1
files = []
for name in on_disk:
    if name in live:
        state = "live" if name in was else "new"
    else:
        state = "removed" if was.get(name, {}).get("state") in ("new", "live") else "dead"
    files.append({"name": name, "state": state, "rows": inside[name]})
files += [{"name": n, "state": "gone", "rows": f["rows"]} for n, f in was.items() if n not in on_disk and f["state"] != "gone"]

history.append({"step": step, "version": commits[-1]["version"], "commits": [c for c in commits if c["version"] > seen], "files": files, "answer": answer})
with open(HISTORY, "w") as out:
    json.dump(history, out)
if not os.environ.get("WALK_KEEP_ALIVE"):          # the dashboard keeps one session running (walk_server.py)
    spark.stop()
