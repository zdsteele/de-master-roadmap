from pyspark import StorageLevel
from pyspark.sql import functions as F
from common import session, title, timed, finish

spark = session("lab07-cache", spark__sql__adaptive__enabled="false")
df = (spark.range(0, 2_000_000)
      .withColumn("h", F.sha2(F.col("id").cast("string"), 256))
      .withColumn("k", F.col("id") % 100))
run = lambda d: d.groupBy("k").agg(F.max("h")).collect()

title("Without cache: every action recomputes the lineage")
timed("run 1", lambda: run(df))
timed("run 2", lambda: run(df))

title("With cache: first action fills it, later actions reuse it")
df.persist(StorageLevel.MEMORY_AND_DISK)
timed("run 1 (fills cache)", lambda: run(df))
timed("run 2 (reads cache)", lambda: run(df))
df.groupBy("k").count().explain()
df.unpersist()

title("Force a heavy sort, then check Spill in the UI (Stages tab)")
spark.conf.set("spark.sql.shuffle.partitions", 2)
timed("global sort, 2 partitions", lambda: df.sortWithinPartitions("h").write.format("noop").mode("overwrite").save())
timed("repartition + sort", lambda: df.repartition(2, "k").sortWithinPartitions("h").write.format("noop").mode("overwrite").save())
finish(spark)
