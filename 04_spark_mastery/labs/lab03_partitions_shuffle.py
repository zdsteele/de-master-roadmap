from pyspark.sql import functions as F
from common import session, title, timed, finish

spark = session("lab03-shuffle", spark__sql__adaptive__enabled="false")
df = spark.range(0, 5_000_000, numPartitions=8).withColumn("k", F.col("id") % 1000)

title("coalesce vs repartition")
print("start:", df.rdd.getNumPartitions())
df.coalesce(2).explain()
df.repartition(2).explain()

title("Same aggregation, different shuffle partition counts")
for n in (2, 8, 200, 2000):
    spark.conf.set("spark.sql.shuffle.partitions", n)
    timed(f"{n:>5} partitions", lambda: df.groupBy("k").count().write.format("noop").mode("overwrite").save())

title("How rows land in partitions after hashing")
(df.repartition(8, "k").groupBy(F.spark_partition_id().alias("partition")).count()
   .orderBy("partition").show())
finish(spark)
