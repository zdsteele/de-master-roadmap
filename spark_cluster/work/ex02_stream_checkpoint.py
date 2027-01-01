"""EX02 - Structured Streaming checkpoint mechanics + reading a Delta table that gets UPDATEd/DELETEd under a stream.

Concepts
  * A stream's *position* lives ONLY in the checkpoint dir:
        <ckpt>/metadata        stream id
        <ckpt>/offsets/N       "what batch N PLANS to read"  (written BEFORE processing: write-ahead)
        <ckpt>/commits/N       "batch N finished"            (written AFTER the sink commit)
        <ckpt>/sources/0/...   source-specific state
    For a Delta *source*, an offset = (reservoirVersion, index within that commit's files, isStartingVersion)
    i.e. a position in the SOURCE TABLE'S OWN CHANGE LOG (_delta_log).  Restart => resume after the last committed batch.
  * Delta streaming source only understands APPEND-ONLY commits. If a commit contains remove-with-dataChange
    (UPDATE / DELETE / MERGE rewrote files) the stream cannot tell "rewritten rows" from "new rows" and FAILS:
        DeltaUnsupportedOperationException: Detected a data update ... This is currently not supported.
    Escape hatches (source options):
        ignoreDeletes=true       tolerate DELETEs that drop whole partitions only
        skipChangeCommits=true   skip ANY commit that changes existing data (recommended; ignoreChanges is deprecated)
    The price of skipChangeCommits: those updated rows NEVER reach downstream. SILENT staleness.  (Use CDF for that.)
Run:  ./submit.ps1 ex02_stream_checkpoint.py
"""
from common import BASE, banner, cat, get_spark, reset, tree
from datagen import T0, append_landing, gen_events

spark = get_spark("ex02-checkpoint")
LAND, BRONZE, CKPT = f"{BASE}/ex02/landing", f"{BASE}/ex02/bronze", f"{BASE}/ex02/_ckpt/bronze"
reset(f"{BASE}/ex02")


def run_stream(**src_opts):
    df = spark.readStream.format("delta").options(**src_opts).load(LAND)
    q = (df.writeStream.format("delta").option("checkpointLocation", CKPT)
         .trigger(availableNow=True).start(BRONZE))          # availableNow: process everything pending, then stop
    q.awaitTermination()
    got = sum(p["numInputRows"] for p in q.recentProgress)
    print(f"  -> stream processed {got} input rows; bronze now has {spark.read.format('delta').load(BRONZE).count()} rows")


banner("1. batch A lands (source v0) -> stream it")
append_landing(spark, LAND, gen_events(1000, T0, id_prefix="a"))
run_stream()
tree(CKPT)
print("\n--- offsets/0 (the plan: a position in the source's _delta_log) ---")
cat(f"{CKPT}/offsets/0")
print("--- commits/0 ---")
cat(f"{CKPT}/commits/0")

banner("2. batch B lands (source v1) -> stream resumes: ONLY the 500 new rows are read")
append_landing(spark, LAND, gen_events(500, T0, id_prefix="b"))
run_stream()
print("\n--- offsets/1: note reservoirVersion moved to 1, isStartingVersion=false ---")
cat(f"{CKPT}/offsets/1")

banner("3. UPDATE the SOURCE table out from under the stream (a data-changing commit), then add batch C")
spark.sql(f"UPDATE delta.`{LAND}` SET value = -1.0 WHERE event_id = 'a0000001'")
append_landing(spark, LAND, gen_events(300, T0, id_prefix="c"))
print("  running the stream WITHOUT skipChangeCommits ...")
try:
    run_stream()
except Exception as e:
    msg = str(e)
    print("  *** FAILED as expected ***")
    print("  ", msg[:700].replace("\n", "\n   "))
print("\n  The checkpoint did NOT advance: commits/ still ends at batch 1:")
tree(f"{CKPT}/commits")

banner("4. same stream with skipChangeCommits=true -> succeeds, but the UPDATE is invisible downstream")
run_stream(skipChangeCommits="true")
print("  source says  :", spark.read.format("delta").load(LAND).filter("event_id='a0000001'").select("value").first())
print("  bronze says  :", spark.read.format("delta").load(BRONZE).filter("event_id='a0000001'").select("value").first())
print("  ^ they disagree.  That is the silent-staleness cost of skipChangeCommits.")

banner("5. LOOK / ANSWER")
print("""
  a) Delete BRONZE (not the checkpoint) and rerun: why does the stream write NOTHING?  (checkpoint says 'done'.)
  b) Delete the CHECKPOINT (not bronze) and rerun: how many rows does bronze have, and why? (-> ex05)
  c) Why is offsets/N written before commits/N?  What happens if the job dies between them?
  d) Re-do step 3 with Change Data Feed:  ALTER TABLE ... SET TBLPROPERTIES (delta.enableChangeDataFeed = true)
     then readStream.option('readChangeFeed','true') - you now see update_preimage / update_postimage rows.
""")
spark.stop()
