"""Synthetic event generator (plain Python) that writes into a Delta *landing* table with deliberately
injected: duplicates, NULL values in some copies, late events, and out-of-order timestamps.

Schema: event_id STRING, device STRING, event_time TIMESTAMP, value DOUBLE (nullable), ingest_seq LONG
"""
import random
from datetime import datetime, timedelta

from pyspark.sql.types import (DoubleType, LongType, StringType, StructField, StructType, TimestampType)

SCHEMA = StructType([
    StructField("event_id", StringType()),
    StructField("device", StringType()),
    StructField("event_time", TimestampType()),
    StructField("value", DoubleType()),
    StructField("ingest_seq", LongType()),
])

_seq = [0]


def gen_events(n, start, *, step_s=1, devices=5, dup_rate=0.0, copy_null_rate=0.4, null_rate=0.0,
               late_rate=0.0, late_by=timedelta(hours=1), shuffle=True, seed=7, id_prefix="e"):
    """Return a list of tuples.
    dup_rate        fraction of events that get an extra duplicate copy (same device+event_id)
    copy_null_rate  chance that a duplicate copy has value=NULL (this is what triggers the dedup bug)
    null_rate       chance that an ORIGINAL has value=NULL
    late_rate       fraction whose event_time is moved back by `late_by` (arrives late relative to a watermark)
    shuffle         randomise order inside the batch (out-of-order arrival)
    """
    rnd = random.Random(seed)
    rows = []
    for i in range(n):
        dev = f"dev{rnd.randrange(devices)}"
        eid = f"{id_prefix}{i:07d}"
        t = start + timedelta(seconds=i * step_s)
        if rnd.random() < late_rate:
            t -= late_by
        val = None if rnd.random() < null_rate else round(rnd.uniform(0, 100), 2)
        rows.append((eid, dev, t, val))
        if rnd.random() < dup_rate:
            v2 = None if rnd.random() < copy_null_rate else val
            rows.append((eid, dev, t, v2))
    if shuffle:
        rnd.shuffle(rows)
    out = []
    for r in rows:
        _seq[0] += 1
        out.append((*r, _seq[0]))
    return out


def append_landing(spark, path, rows):
    """Append one batch = one Delta commit (one table version)."""
    spark.createDataFrame(rows, SCHEMA).write.format("delta").mode("append").save(path)
    return len(rows)


T0 = datetime(2026, 1, 1, 12, 0, 0)
