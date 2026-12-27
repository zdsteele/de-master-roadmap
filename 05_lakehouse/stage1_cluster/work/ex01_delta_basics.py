"""EX01 - Delta Lake mechanics: transaction log, versions, time travel, MERGE, OPTIMIZE, VACUUM.

What to watch: every write is ONE new JSON file in _delta_log. Data files (parquet) are immutable; an UPDATE
writes NEW files and logs `remove` for the old ones. Time travel = replay the log up to version N.
Run:  ./submit.ps1 ex01_delta_basics.py
"""
from delta.tables import DeltaTable
from pyspark.sql import functions as F

from common import BASE, banner, delta_log, get_spark, reset, tree

spark = get_spark("ex01-delta-basics")
P = f"{BASE}/ex01/customers"
reset(f"{BASE}/ex01")

banner("1. create (v0) and append (v1)")
spark.range(0, 10).withColumn("name", F.concat(F.lit("c"), F.col("id").cast("string"))).withColumn("plan", F.lit("free")) \
    .write.format("delta").save(P)
spark.range(10, 20).withColumn("name", F.concat(F.lit("c"), F.col("id").cast("string"))).withColumn("plan", F.lit("free")) \
    .write.format("delta").mode("append").save(P)
tree(P)

banner("2. UPDATE and DELETE = copy-on-write: new files added, old files REMOVED in the log (not deleted from disk)")
spark.sql(f"UPDATE delta.`{P}` SET plan = 'pro' WHERE id < 5")
spark.sql(f"DELETE FROM delta.`{P}` WHERE id >= 18")
delta_log(P)
print("\nRead the actual JSON of the UPDATE commit (version 2) - find the add/remove pairs:")
print(open(f"{P}/_delta_log/00000000000000000002.json").read()[:1500], "...")

banner("3. time travel")
for v in (1, 2, 3):
    n = spark.read.format("delta").option("versionAsOf", v).load(P)
    pro = n.filter("plan = 'pro'").count()
    print(f"  version {v}: {n.count()} rows, pro={pro}")
spark.sql(f"DESCRIBE HISTORY delta.`{P}`").select("version", "operation", "operationMetrics").show(truncate=80)

banner("4. MERGE (upsert): the workhorse of silver layers")
updates = spark.createDataFrame([(3, "c3-renamed", "enterprise"), (100, "new100", "free")], "id long, name string, plan string")
(DeltaTable.forPath(spark, P).alias("t").merge(updates.alias("s"), "t.id = s.id")
    .whenMatchedUpdateAll().whenNotMatchedInsertAll().execute())
spark.read.format("delta").load(P).filter("id in (3, 100)").show()

banner("5. many tiny commits -> many small files -> OPTIMIZE compacts them")
for i in range(30):
    spark.range(1000 + i * 10, 1000 + i * 10 + 10).withColumn("name", F.lit("x")).withColumn("plan", F.lit("free")) \
        .write.format("delta").mode("append").save(P)
before = spark.sql(f"DESCRIBE DETAIL delta.`{P}`").select("numFiles", "sizeInBytes").first()
spark.sql(f"OPTIMIZE delta.`{P}`").show(truncate=60)
after = spark.sql(f"DESCRIBE DETAIL delta.`{P}`").select("numFiles", "sizeInBytes").first()
print(f"  files before OPTIMIZE: {before.numFiles}   after: {after.numFiles}")

banner("6. VACUUM: physically deletes files no longer referenced AND older than the retention window (default 7 days)")
spark.sql(f"VACUUM delta.`{P}` DRY RUN").show(truncate=False)
print("  (empty = nothing is older than 7 days yet. Safety check: try `VACUUM ... RETAIN 0 HOURS` and read the error.)")
try:
    spark.sql(f"VACUUM delta.`{P}` RETAIN 0 HOURS")
except Exception as e:
    print("  refused as expected:", str(e).splitlines()[0][:200])
print("""
  QUESTIONS TO ANSWER (write the answers in notes.md):
  a) After OPTIMIZE, can you still time-travel to version 2?  Why?  After a real VACUUM past retention?
  b) Why did UPDATE of 5 rows rewrite whole files?   What would deletion vectors change?
  c) Where does Delta find 'the latest version' without listing every JSON?  (look for _last_checkpoint / *.checkpoint.parquet)
""")
tree(f"{P}/_delta_log", max_files=15)
spark.stop()
