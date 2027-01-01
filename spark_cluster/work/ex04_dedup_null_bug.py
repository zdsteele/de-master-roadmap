"""EX04 - The dedup bug: ONE null copy discards the ENTIRE duplicate group.

The buggy routine groups duplicates (device, event_id) and picks a winning value per group, but its
"is this group usable?" test is `n_copies == n_non_null_copies`  (equivalently `bool_and(value IS NOT NULL)`,
`count(*) = count(value)`, `size(collect_list(value)) = count(*)`, `min(value) IS NOT NULL AND ...`).
If even ONE copy has a NULL, the group fails the test and the good, agreeing copies are thrown away with it.
Correct rule: drop a group ONLY when EVERY copy is NULL (n_non_null = 0).

Run:  ./submit.ps1 ex04_dedup_null_bug.py
"""
from pyspark.sql import functions as F

from common import BASE, banner, get_spark, reset
from datagen import SCHEMA, T0, gen_events

spark = get_spark("ex04-dedup")
LAND = f"{BASE}/ex04/landing"
reset(f"{BASE}/ex04")
KEYS = ["device", "event_id"]

banner("1. landing table: 20k events, 25% duplicated, half of the duplicate copies carry NULL, 3% originals NULL")
spark.createDataFrame(gen_events(20000, T0, dup_rate=0.25, copy_null_rate=0.5, null_rate=0.03), SCHEMA) \
    .write.format("delta").save(LAND)
raw = spark.read.format("delta").load(LAND)
print("  raw rows:", raw.count(), "  distinct (device,event_id) groups:", raw.select(*KEYS).distinct().count())


def dedup_buggy(df):
    g = df.groupBy(*KEYS).agg(F.count(F.lit(1)).alias("n"), F.count("value").alias("n_nonnull"),
                              F.max("value").alias("value"), F.max("event_time").alias("event_time"))
    return g.where("n = n_nonnull").drop("n", "n_nonnull")          # BUG: any NULL copy kills the group


def dedup_fixed(df):
    g = df.groupBy(*KEYS).agg(F.count("value").alias("n_nonnull"),
                              F.max("value").alias("value"), F.max("event_time").alias("event_time"))
    return g.where("n_nonnull > 0").drop("n_nonnull")               # FIX: drop only if ALL copies are NULL


buggy, fixed = dedup_buggy(raw).cache(), dedup_fixed(raw).cache()

banner("2. BEFORE (buggy) vs AFTER (fixed)")
# ground truth: every group that has at least one non-null copy SHOULD survive
should_survive = raw.where("value IS NOT NULL").select(*KEYS).distinct()
lost_buggy = should_survive.join(buggy.select(*KEYS), KEYS, "left_anti")
lost_fixed = should_survive.join(fixed.select(*KEYS), KEYS, "left_anti")
print(f"  groups that deserve to survive      : {should_survive.count()}")
print(f"  buggy output rows                   : {buggy.count()}")
print(f"  fixed output rows                   : {fixed.count()}")
print(f"  groups WRONGLY LOST by buggy version: {lost_buggy.count()}")
print(f"  groups WRONGLY LOST by fixed version: {lost_fixed.count()}   <- must be 0")
print("\n  examples of silently lost groups (raw copies shown):")
lost_buggy.limit(3).join(raw, KEYS).orderBy(*KEYS).select("device", "event_id", "value").show()

banner("3. verification query you would run after the fix (also works as a data-quality test in a pipeline)")
spark.sql  # keep import-style reminder: the same logic in SQL
fixed.createOrReplaceTempView("fixed")
raw.createOrReplaceTempView("raw")
spark.sql("""
  SELECT 'groups with a good value but missing from output' AS check, COUNT(*) AS violations
  FROM (SELECT device, event_id FROM raw GROUP BY device, event_id HAVING COUNT(value) > 0) r
  LEFT ANTI JOIN fixed f ON f.device = r.device AND f.event_id = r.event_id
  UNION ALL
  SELECT 'output rows with NULL value', COUNT(*) FROM fixed WHERE value IS NULL
  UNION ALL
  SELECT 'duplicate keys in output', COUNT(*) FROM (SELECT device, event_id FROM fixed GROUP BY 1, 2 HAVING COUNT(*) > 1)
""").show(truncate=False)

banner("LOOK / ANSWER")
print("""
  a) Why does the bug survive code review?  (the HAVING/filter reads like a sensible 'completeness' check.)
  b) The fix picks MAX(value) among non-null copies. When copies DISAGREE (3 vs 4) what should happen? Add a
     'conflict' column = count(distinct value) > 1 and decide: take latest ingest_seq? quarantine?  (business rule!)
  c) Where else does 'NULL poisons the group' show up?  AVG ignores NULL, but `a = b` with NULL is NULL (not true).
     `NOT IN (subquery with NULL)` returns nothing.  `COUNT(col)` vs `COUNT(*)`.
""")
spark.stop()
