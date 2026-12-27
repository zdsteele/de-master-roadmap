from pyspark.sql import functions as F
from common import session, title, timed, finish

spark = session("lab06-skew", spark__sql__autoBroadcastJoinThreshold="-1", spark__sql__shuffle__partitions="8")
# 90% of rows share key 0
facts = spark.range(0, 3_000_000).withColumn("k", F.when(F.col("id") % 10 < 9, 0).otherwise(F.col("id") % 1000))
dims = spark.range(0, 1000).select(F.col("id").alias("k"))
run = lambda df: df.write.format("noop").mode("overwrite").save()

title("Rows per shuffle partition")
spark.conf.set("spark.sql.adaptive.enabled", "false")
facts.repartition(8, "k").groupBy(F.spark_partition_id().alias("p")).count().orderBy("p").show()
timed("plain join, AQE off", lambda: run(facts.join(dims, "k")))

title("Salting: split the hot key into 8 sub-keys")
salts = spark.range(8).select(F.col("id").alias("salt"))
salted_facts = facts.withColumn("salt", F.col("id") % 8)
salted_dims = dims.crossJoin(F.broadcast(salts))
salted_facts.repartition(8, "k", "salt").groupBy(F.spark_partition_id().alias("p")).count().orderBy("p").show()
timed("salted join", lambda: run(salted_facts.join(salted_dims, ["k", "salt"])))

title("AQE with skew thresholds lowered to suit this tiny dataset")
spark.conf.set("spark.sql.adaptive.enabled", "true")
spark.conf.set("spark.sql.adaptive.skewJoin.skewedPartitionThresholdInBytes", "1MB")
spark.conf.set("spark.sql.adaptive.advisoryPartitionSizeInBytes", "1MB")
joined = facts.join(dims, "k")
timed("AQE join", lambda: joined._jdf.queryExecution().toRdd().count())
joined.explain()
finish(spark)
