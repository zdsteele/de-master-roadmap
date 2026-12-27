from pyspark.sql import functions as F
from common import session, title, timed, finish

spark = session("lab09-storage")
base = "/tmp/lab09"
df = spark.range(0, 1_000_000).withColumn("day", F.col("id") % 10)

title("Small files problem")
df.repartition(200).write.format("delta").mode("overwrite").save(f"{base}/many")
df.coalesce(1).write.format("delta").mode("overwrite").save(f"{base}/one")
for name in ("many", "one"):
    path = f"{base}/{name}"
    print(name, spark.sql(f"DESCRIBE DETAIL delta.`{path}`").select("numFiles", "sizeInBytes").first().asDict())
    timed(f"read {name}", lambda: spark.read.format("delta").load(path).agg(F.sum("id")).collect())

title("OPTIMIZE compacts them")
spark.sql(f"OPTIMIZE delta.`{base}/many`")
print(spark.sql(f"DESCRIBE DETAIL delta.`{base}/many`").select("numFiles").first().asDict())

title("The transaction log keeps history")
spark.sql(f"DESCRIBE HISTORY delta.`{base}/many`").select("version", "operation").show()
finish(spark)
