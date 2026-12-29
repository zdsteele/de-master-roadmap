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
title("From partitions to files in a Delta table")
base = "/data/spark_mastery/lab03"      # in 05_lakehouse/stage1_cluster/data on your computer
states = (spark.range(0, 60, numPartitions=3)      # 3 tasks, each holding rows from both states
          .withColumn("state", F.when(F.col("id") % 2 == 0, "TX").otherwise("CA")))


def write(label, frame, table, folders=True, mode="overwrite"):
    writer = frame.write.format("delta").mode(mode)
    if folders:
        writer = writer.partitionBy("state")
    writer.save(f"{base}/{table}")
    files = sorted(f.split(f"/lab03/{table}/")[1] for f in spark.read.format("delta").load(f"{base}/{table}").inputFiles())
    print(f"\n{label}: {len(files)} files in the table")
    for name in files:
        folder, _, filename = name.rpartition("/")
        print("   ", (folder + "/" if folder else "") + filename[:10] + "...parquet")


write("A) plain write", states, "plain", folders=False)
write("B) partitionBy state", states, "by_state")
write("C) repartition by state first", states.repartition("state"), "by_state")
write("D) coalesce(1) first", states.coalesce(1), "by_state")
write("E) append: the old files stay, new ones are added", states, "by_state", mode="append")
finish(spark)
