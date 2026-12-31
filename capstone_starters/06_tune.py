# Pick your slowest query. Read its plan and the Spark UI, change ONE thing, and time it again.
import time

BASE = "/data/capstone"
df = spark.read.format("delta").load(f"{BASE}/silver")
query = df.groupBy(df.columns[0]).count()    # replace with your own slow query

start = time.time()
query.write.format("noop").mode("overwrite").save()    # runs everything, writes nothing
print(f"took {time.time() - start:.2f} s")
query.explain()

# before: ___ s   after: ___ s   what I changed and why: ___
