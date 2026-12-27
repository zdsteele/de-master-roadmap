from pyspark.sql import functions as F
from common import session, title, finish

spark = session("lab04-plans")
path = "/tmp/lab04_sales"
(spark.range(0, 200_000)
 .select("id", (F.col("id") % 5).alias("region"), (F.rand(1) * 100).alias("amount"), F.sha2(F.col("id").cast("string"), 256).alias("payload"))
 .write.mode("overwrite").partitionBy("region").parquet(path))

q = (spark.read.parquet(path)
     .select("id", "region", "amount", "payload")
     .filter("region = 2")
     .filter(F.col("amount") > 50)
     .select("id", "amount"))

title("All plan stages: parsed, analyzed, optimized, physical")
q.explain(extended=True)

title("Formatted: look for PartitionFilters, PushedFilters, ReadSchema")
q.explain("formatted")
finish(spark)
