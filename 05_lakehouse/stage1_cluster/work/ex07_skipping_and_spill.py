"""EX07 - Data skipping / file pruning, OPTIMIZE ZORDER, and shuffle spill.

DATA SKIPPING: Delta stores per-file min/max/nullCount for the first 32 columns in the log (`add.stats`).
A filter `id = X` lets the planner skip every file whose [min,max] excludes X - only if the data is CLUSTERED on id.
If every file spans the whole id range, nothing can be skipped.  We prove it with the scan metrics from the Spark UI.

SPILL: when an operator (sort / hash agg / sort-merge-join) needs more execution memory than it has, it writes
sorted runs to local disk ("spill") and merges them.  Symptoms: 'Spill (memory/disk)' in the Stages tab. Causes:
too few shuffle partitions (big partitions), skew (one huge key), wide rows, small executors.
Run:  ./submit.ps1 ex07_skipping_and_spill.py
"""
import json

from pyspark.sql import functions as F

from common import BASE, banner, get_spark, reset, scan_metrics, spill_report

spark = get_spark("ex07-skipping-spill", **{"spark.sql.autoBroadcastJoinThreshold": "-1"})
RAND, SORTED, Z = f"{BASE}/ex07/random", f"{BASE}/ex07/sorted", f"{BASE}/ex07/zordered"
reset(f"{BASE}/ex07")
N = 2_000_000

banner("1. same data, three physical layouts")
base = spark.range(N).withColumn("payload", F.rpad(F.md5(F.col("id").cast("string")), 40, "x"))
shuffled = base.withColumn("k", F.rand(1)).repartition(16, "k").drop("k")                 # ids scattered over every file
shuffled.write.format("delta").save(RAND)
base.repartitionByRange(16, "id").write.format("delta").save(SORTED)                       # ids clustered per file
spark.read.format("delta").load(RAND).write.format("delta").save(Z)
# OPTIMIZE bin-packs towards ~1 GB files by default -> our 70 MB table would become ONE file and nothing could be
# skipped. Cap the target file size so ZORDER produces several, id-clustered files.
spark.conf.set("spark.databricks.delta.optimize.maxFileSize", str(8 * 1024 * 1024))
spark.sql(f"OPTIMIZE delta.`{Z}` ZORDER BY (id)")                                           # compact + cluster
for name, p in (("random", RAND), ("range-sorted", SORTED), ("zordered", Z)):
    d = spark.sql(f"DESCRIBE DETAIL delta.`{p}`").first()
    print(f"  {name:<13} numFiles={d.numFiles}")

banner("2. peek at the stats Delta keeps per file (first file of the sorted table)")
import os
log = sorted(f for f in os.listdir(f"{SORTED}/_delta_log") if f.endswith(".json"))[0]
for line in open(f"{SORTED}/_delta_log/{log}"):
    a = json.loads(line)
    if "add" in a:
        print("  ", a["add"]["path"][:40], a["add"].get("stats"))
        break

banner("3. point lookup  id = 1234567  on each layout - how many files were actually read?")
for name, p in (("random", RAND), ("range-sorted", SORTED), ("zordered", Z)):
    spark.read.format("delta").load(p).filter("id = 1234567").collect()
    scan_metrics(spark, name)
print("\n  Observed on this cluster: random layout reads ALL 16 files; range-sorted reads 1 (4.5 MiB); zordered reads a few.")
print("  'output rows' > 1 because a parquet file is the skipping unit; rows inside the file are filtered afterwards.")
print("  Also check the plan:  spark.read...filter(...).explain('formatted')  -> PushedFilters / DataFilters")

banner("4. shuffle spill: sort-merge join of two ~5M row, ~0.6 GB inputs with TOO FEW shuffle partitions")
spark.conf.set("spark.sql.adaptive.enabled", "false")     # AQE would otherwise re-plan partition counts and hide the effect
M = 5_000_000
mk = lambda c: spark.range(M).withColumn(c, F.rpad(F.md5(F.col("id").cast("string")), 100, "x"))
a, b = mk("pa"), mk("pb")
spill_report(spark, "baseline")
spark.conf.set("spark.sql.shuffle.partitions", "2")       # ~300 MB per task per side vs ~280 MB execution memory
a.join(b, "id").agg(F.count("*")).show()
spill_report(spark, "join with 2 shuffle partitions")
spark.conf.set("spark.sql.shuffle.partitions", "48")      # ~25 MB per task: fits in memory
a.join(b, "id").agg(F.count("*")).show()
spill_report(spark, "join with 48 shuffle partitions")
print("""
  Experiments:  - set executor memory lower (spark.executor.memory=512m) -> more spill
                - join on a skewed key (e.g. id % 10) -> one task spills, others don't: see Stages -> task metrics
                - turn on AQE skew handling: spark.sql.adaptive.skewJoin.enabled (default true) and compare
                - broadcast the small side (remove the -1 threshold) -> no shuffle at all
""")
spark.stop()
