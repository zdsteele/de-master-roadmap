from operator import add

from pyspark.sql import functions as F

from common import session, title, timed, finish

spark = session("lab19-rdds")
sc = spark.sparkContext

title("Partitions: glom() shows what sits in each one (small data only)")
numbers = sc.parallelize(range(1, 13), 3)
print(numbers.glom().collect())
print(numbers.mapPartitionsWithIndex(lambda i, rows: [(i, sum(rows))]).collect())

title("Lineage is built first; nothing runs until an action")
words = sc.parallelize("to be or not to be that is the question".split(), 2)
counts = words.map(lambda w: (w, 1)).reduceByKey(add)
print(counts.toDebugString().decode())          # indentation marks a shuffle boundary
print(sorted(counts.collect(), key=lambda kv: (-kv[1], kv[0]))[:3])

title("How many partitions comes out of each set operation?")
a = sc.parallelize([1, 2, 3, 4, 4], 2)
b = sc.parallelize([3, 4, 5], 3)
for name, rdd in [("union", a.union(b)), ("intersection", a.intersection(b)), ("subtract", a.subtract(b)),
                  ("cartesian", a.cartesian(b)), ("distinct", a.distinct()), ("coalesce(1)", a.coalesce(1))]:
    shuffles = "ShuffledRDD" in rdd.toDebugString().decode()
    print(f"{name:<13} partitions={rdd.getNumPartitions():<3} shuffle={'yes' if shuffles else 'no':<4} rows={sorted(rdd.collect())[:8]}")

title("map vs mapPartitions: how often does the setup run?")
setups = sc.accumulator(0)


def per_row(x):
    setups.add(1)                                # pretend this opens a database connection
    return x


def per_partition(rows):
    setups.add(1)
    yield from rows


numbers.map(per_row).count()
print("setups with map:", setups.value)
before = setups.value
numbers.mapPartitions(per_partition).count()
print("setups with mapPartitions:", setups.value - before)

title("The same sum three ways")
n = 5_000_000
spark.range(n).agg(F.sum(F.col("id") * 2)).collect()    # Spark's first query pays a warm-up; do not time that
timed("RDD of Python ints", lambda: print(sc.range(n, numSlices=4).map(lambda x: x * 2).reduce(add)))
timed("DataFrame        ", lambda: print(spark.range(n).agg(F.sum(F.col("id") * 2)).first()[0]))
timed("DataFrame -> .rdd", lambda: print(spark.range(n).rdd.map(lambda r: r.id * 2).reduce(add)))
finish(spark)
