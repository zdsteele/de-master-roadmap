# Get new data in, a piece at a time, and keep it exactly as it arrived.
# 1. Put your downloaded CSV files in:  05_lakehouse/spark_cluster/data/capstone/landing/
# 2. Press Run. Add another file and Run again: only the new file is read.
import os

BASE = "/data/capstone"                      # the same folder, as Spark sees it
LANDING, BRONZE = f"{BASE}/landing", f"{BASE}/bronze"
os.makedirs(LANDING, exist_ok=True)
files = os.listdir(LANDING)
print("files in landing:", files)

if files:
    schema = spark.read.option("header", True).option("inferSchema", True).csv(LANDING).schema    # change for JSON or parquet
    (spark.readStream.schema(schema).option("header", True).csv(LANDING)
        .withColumn("loaded_at", F.current_timestamp())
        .writeStream.format("delta")
        .option("checkpointLocation", f"{BASE}/checkpoints/bronze")    # remembers which files were already read
        .trigger(availableNow=True)
        .start(BRONZE)
        .awaitTermination())
    spark.read.format("delta").load(BRONZE).show(5, truncate=False)
    print("bronze rows:", spark.read.format("delta").load(BRONZE).count())
else:
    print("Put a file in the landing folder, then press Run again.")
