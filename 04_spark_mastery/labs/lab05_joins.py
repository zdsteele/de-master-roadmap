from pyspark.sql import functions as F
from common import session, title, timed, finish

spark = session("lab05-joins", spark__sql__adaptive__enabled="false")
big = spark.range(0, 3_000_000).withColumn("k", F.col("id") % 10_000)
small = spark.range(0, 10_000).select(F.col("id").alias("k"), F.concat(F.lit("name_"), "id").alias("name"))
run = lambda df: df.write.format("noop").mode("overwrite").save()

title("Default: small side is under the threshold, so it is broadcast")
big.join(small, "k").explain()
timed("broadcast hash join", lambda: run(big.join(small, "k")))

title("Broadcast disabled: sort-merge join")
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", -1)
big.join(small, "k").explain()
timed("sort-merge join", lambda: run(big.join(small, "k")))

title("Hint overrides the setting")
big.join(F.broadcast(small), "k").explain()

title("Non-equi join: nested loop")
spark.range(100).alias("a").join(spark.range(100).alias("b"), F.col("a.id") < F.col("b.id")).explain()
finish(spark)
