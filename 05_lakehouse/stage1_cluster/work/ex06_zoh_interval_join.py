"""EX06 - Zero-order-hold + interval-overlap join, and the strict-inequality boundary bug.

Zero-order hold: a slowly changing signal is stored as sparse readings; each reading's value "holds" until the next
reading arrives.  Turn readings into intervals [ts, lead(ts)) with lead() over the sensor's timeline.
Then join the intervals to time-ranged "stage" records: two ranges [s,e] and [a,b] overlap iff  s <= b AND e >= a.
BUG: writing  s < b AND e > a  (strict) silently fails to match
    * a ZERO-DURATION stage (a == b) that sits exactly on a reading boundary, and
    * stages that merely touch a boundary.
Run:  ./submit.ps1 ex06_zoh_interval_join.py
"""
from datetime import datetime

from pyspark.sql import functions as F
from pyspark.sql.window import Window

from common import banner, get_spark

spark = get_spark("ex06-zoh")
t = lambda hh, mm: datetime(2026, 1, 1, hh, mm)

readings = spark.createDataFrame(
    [("S1", t(12, 0), 10.0), ("S1", t(12, 10), 20.0), ("S1", t(12, 25), 30.0), ("S1", t(12, 40), 15.0)],
    "sensor_id string, ts timestamp, value double")
stages = spark.createDataFrame([
    ("S1", "A_normal",        t(12, 5),  t(12, 12)),     # spans a boundary (12:10)
    ("S1", "B_zero_inside",   t(12, 15), t(12, 15)),     # zero duration, strictly INSIDE interval [12:10,12:25)
    ("S1", "C_zero_on_edge",  t(12, 25), t(12, 25)),     # zero duration, exactly ON the reading at 12:25
    ("S1", "D_open_ended",    t(12, 45), t(12, 50)),     # after the last reading: needs the open-ended hold
], "sensor_id string, stage string, start_ts timestamp, end_ts timestamp")

banner("1. readings -> hold intervals with lead(ts)")
w = Window.partitionBy("sensor_id").orderBy("ts")
FAR = F.lit(datetime(9999, 12, 31))
iv = readings.withColumn("s", F.col("ts")).withColumn("e", F.coalesce(F.lead("ts").over(w), FAR)).select("sensor_id", "s", "e", "value")
iv.show(truncate=False)

def join(strict):
    cond = (F.col("s") < F.col("end_ts")) & (F.col("e") > F.col("start_ts")) if strict \
        else (F.col("s") <= F.col("end_ts")) & (F.col("e") >= F.col("start_ts"))
    return stages.join(iv, ["sensor_id"]).where(cond)

banner("2. BEFORE: strict inequalities (< / >)")
strict = join(True)
strict.select("stage", "s", "e", "value").orderBy("stage", "s").show(truncate=False)
print("  stages with ZERO matches:", [r.stage for r in stages.join(strict.select("stage").distinct(), "stage", "left_anti").collect()])

banner("3. AFTER: inclusive inequalities (<= / >=)")
incl = join(False)
incl.select("stage", "s", "e", "value").orderBy("stage", "s").show(truncate=False)
print("  stages with ZERO matches:", [r.stage for r in stages.join(incl.select("stage").distinct(), "stage", "left_anti").collect()])

banner("4. verification: rows only the inclusive join finds")
strict.createOrReplaceTempView("strict_m"); incl.createOrReplaceTempView("incl_m")
spark.sql("SELECT i.stage, i.s, i.e, i.value FROM incl_m i LEFT ANTI JOIN strict_m x ON x.stage = i.stage AND x.s = i.s ORDER BY 1,2").show(truncate=False)

print("""
  THINK: inclusive-on-both-ends also matches intervals that merely TOUCH a stage (stage A..12:10 vs interval starting
  12:10).  For a real ZOH signal that is usually what you want for zero-duration events, but for ranged stages you may
  want half-open logic  s < b AND e > a   PLUS a special case   OR (a = b AND s <= a AND a < e).
  Decide per business meaning, write it down, and TEST the boundary rows - exactly like the 4 stages above.
  (Same pattern as SQL Q17 in 02_sql.)
""")
spark.stop()
