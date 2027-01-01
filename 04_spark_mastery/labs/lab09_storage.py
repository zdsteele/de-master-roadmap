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
title("Splittable or not: how many tasks can read one file?")
spark.conf.set("spark.sql.files.maxPartitionBytes", str(1024 * 1024))     # 1 MB per read task, so a small file is enough
wide = spark.range(0, 500_000).selectExpr("id", "sha1(cast(id as string)) as h").coalesce(1)
for name, fmt, codec in [("csv", "csv", "none"), ("csv + gzip", "csv", "gzip"), ("parquet + gzip", "parquet", "gzip")]:
    path = f"{base}/split_{name.replace(' + ', '_')}"
    wide.write.mode("overwrite").option("compression", codec).option("parquet.block.size", 1024 * 1024).format(fmt).save(path)
    print(f"{name:<15} one file, read in {spark.read.format(fmt).load(path).rdd.getNumPartitions()} partition(s)")
finish(spark)
