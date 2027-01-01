import json
import time
from operator import add
from urllib.request import urlopen

from common import session, title, finish

spark = session("lab20-key-value")
sc = spark.sparkContext


def shuffle_bytes():
    """Total shuffle bytes written so far, from the same numbers the Spark UI shows."""
    time.sleep(1)                                # the UI is updated a moment after a job ends
    with urlopen(f"{sc.uiWebUrl}/api/v1/applications/{sc.applicationId}/stages") as response:
        return sum(stage["shuffleWriteBytes"] for stage in json.load(response))


title("groupByKey vs reduceByKey: same answer, different shuffle")
pairs = sc.parallelize(range(1_000_000), 4).map(lambda i: (i % 100, i))
for name, result in [("groupByKey ", pairs.groupByKey().mapValues(sum)), ("reduceByKey", pairs.reduceByKey(add))]:
    before = shuffle_bytes()
    total = result.values().sum()
    print(f"{name}: total={total}  shuffle written={shuffle_bytes() - before:,} bytes")

title("aggregateByKey: an average, where the running value is a (sum, count) pair")
marks = sc.parallelize([("Aiko", 90), ("Ben", 60), ("Aiko", 70), ("Ben", 80), ("Chen", 55)], 2)
sums = marks.aggregateByKey((0, 0),
                            lambda acc, mark: (acc[0] + mark, acc[1] + 1),       # inside a partition
                            lambda x, y: (x[0] + y[0], x[1] + y[1]))             # across partitions
print(sorted(sums.mapValues(lambda s: s[0] / s[1]).collect()))

title("mapValues keeps the partitioner; map throws it away")
placed = marks.partitionBy(4)
for name, rdd in [("partitionBy", placed), ("then mapValues", placed.mapValues(lambda m: m + 1)),
                  ("then map", placed.map(lambda kv: (kv[0], kv[1] + 1)))]:
    again = rdd.reduceByKey(add, 4)
    print(f"{name:<15} partitioner kept: {rdd.partitioner is not None!s:<6} "
          f"shuffles in the whole lineage after reduceByKey: {again.toDebugString().decode().count('ShuffledRDD')}")

title("A hot key, and a custom partitioner that isolates it")
orders = sc.parallelize([("big_customer", 1)] * 9_000 + [(f"c{i}", 1) for i in range(1_000)], 4)


def isolate(key):
    return 0 if key == "big_customer" else 1 + sum(key.encode()) % 3


print("hash partitioner :", orders.partitionBy(4).glom().map(len).collect())
print("custom partitioner:", orders.partitionBy(4, isolate).glom().map(len).collect())

title("cogroup: both sides of a key together, without flattening them first")
bought = sc.parallelize([("Aiko", "tea"), ("Aiko", "rice"), ("Ben", "nori")])
returned = sc.parallelize([("Aiko", "rice"), ("Chen", "soy")])
for key, (left, right) in sorted(bought.cogroup(returned).collect()):
    print(f"{key:<5} bought={sorted(left)} returned={sorted(right)}")
finish(spark)
