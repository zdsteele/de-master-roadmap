from pyspark.sql import functions as F

from common import session, title, finish

spark = session("lab21-shared-variables")
sc = spark.sparkContext
readings = sc.parallelize(["12", "7", "oops", "31", "", "4", "n/a", "9"], 4)   # 3 are not numbers

title("A plain Python variable does not come back from the executors")
bad = 0


def count_globally(text):
    global bad
    if not text.isdigit():
        bad += 1


readings.foreach(count_globally)
print("driver's `bad` after foreach:", bad)

title("An accumulator does")
acc = sc.accumulator(0)
readings.foreach(lambda text: None if text.isdigit() else acc.add(1))
print("accumulator after foreach (an action):", acc.value)

title("Inside a transformation, the count depends on how often it runs")
seen = sc.accumulator(0)


def parse(text):
    if not text.isdigit():
        seen.add(1)
        return 0
    return int(text)


parsed = readings.map(parse)
print("before any action:", seen.value)
parsed.count()
print("after count():", seen.value)
print("sum:", parsed.sum())
print("after sum() too:", seen.value)

title("Broadcast: ship a lookup table once per executor")
names = {code: f"country-{code}" for code in range(200)}
lookup = sc.broadcast(names)
print(sc.parallelize([3, 5, 999]).map(lambda code: lookup.value.get(code, "unknown")).collect())

title("For a table lookup, a broadcast join says the same thing and Spark can optimise it")
facts = spark.range(1_000_000).withColumn("code", F.col("id") % 200)
dim = spark.createDataFrame(list(names.items()), "code int, name string")
joined = facts.join(F.broadcast(dim), "code")
joined.explain()
print("rows:", joined.count())
lookup.destroy()
finish(spark)
