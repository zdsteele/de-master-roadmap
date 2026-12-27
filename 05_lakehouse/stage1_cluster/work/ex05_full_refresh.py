"""EX05 - Full-refresh semantics (DLT / Lakeflow Declarative Pipelines vs a plain Structured Streaming job).

A declarative pipeline "full refresh" =  (1) TRUNCATE the streaming table  +  (2) RESET its checkpoint,
so the stream starts again from the FIRST version of its source and re-reads EVERYTHING.  Cost scales with
total history, not with new data.  A plain streaming job that keeps its checkpoint only reads the delta.

This script hand-rolls both, with timings, and ALSO shows the classic mistake: reset checkpoint but forget to
truncate the target -> every row is written twice.
Run:  ./submit.ps1 ex05_full_refresh.py
"""
import time

from common import BASE, banner, get_spark, reset
from datagen import T0, append_landing, gen_events

spark = get_spark("ex05-full-refresh")
LAND, TARGET, CKPT = f"{BASE}/ex05/landing", f"{BASE}/ex05/target", f"{BASE}/ex05/_ckpt"
reset(f"{BASE}/ex05")
BATCHES, PER = 30, 5000


def run_stream(label):
    t = time.time()
    q = (spark.readStream.format("delta").load(LAND).writeStream.format("delta")
         .option("checkpointLocation", CKPT).trigger(availableNow=True).start(TARGET))
    q.awaitTermination()
    rows = sum(p["numInputRows"] for p in q.recentProgress)
    total = spark.read.format("delta").load(TARGET).count()
    dt = time.time() - t
    results.append((label, rows, total, dt))
    print(f"  {label:<44} input_rows={rows:<7} target_rows={total:<7} {dt:5.1f}s")


results = []
banner(f"setup: {BATCHES} commits x {PER} rows in the source = {BATCHES} table versions")
for i in range(BATCHES):
    append_landing(spark, LAND, gen_events(PER, T0, id_prefix=f"b{i:02d}_", shuffle=False))

banner("1. first run (everything is new)")
run_stream("initial load")
banner("2. one more batch lands, stream RESUMES from checkpoint (incremental)")
append_landing(spark, LAND, gen_events(PER, T0, id_prefix="new_", shuffle=False))
run_stream("incremental (checkpoint preserved)")

banner("3a. MISTAKE: checkpoint deleted, target NOT truncated")
reset(CKPT)
run_stream("checkpoint reset only  -> DUPLICATES")

banner("3b. correct 'full refresh': truncate target AND reset checkpoint")
reset(CKPT)
spark.sql(f"DELETE FROM delta.`{TARGET}`")
run_stream("full refresh (truncate + reset)")

banner("summary")
print(f"  {'run':<44} {'input rows':>10} {'target rows':>12} {'secs':>6}")
for r in results:
    print(f"  {r[0]:<44} {r[1]:>10} {r[2]:>12} {r[3]:>6.1f}")
print("""
  Take-aways to write down
  * incremental work ~ new data; full refresh work ~ ALL history (here 31x more INPUT ROWS).
    Wall-clock above looks the same because fixed startup/commit overhead (~15s) dominates at this tiny size -
    raise BATCHES / PER at the top of the file until the 'secs' column diverges. Rows read is the honest metric.
  * the checkpoint (not the target table) decides what is 'already processed'.
  * after a full refresh the target is rebuilt from the SOURCE - anything that only existed in the old target
    (manual fixes, rows whose source was vacuumed/expired) is GONE.  Source retention matters!
  * Declarative pipelines let you protect expensive tables: pipelines.reset.allowed = false on the table.
  * Next: stage5 shows the same thing with Spark Declarative Pipelines (pyspark.pipelines).
""")
spark.stop()
