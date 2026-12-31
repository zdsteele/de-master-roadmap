# Silver: one clean row per key. Running this twice must change nothing.
BASE = "/data/capstone"
KEY = "id"                                   # CHANGE THIS: the column that makes a row unique

bronze = spark.read.format("delta").load(f"{BASE}/bronze")
if KEY not in bronze.columns:
    print("Set KEY to one of your columns:", bronze.columns)
else:
    print("rows with no key (rejected):", bronze.where(F.col(KEY).isNull()).count())
    newest = Window.partitionBy(KEY).orderBy(F.col("loaded_at").desc())
    clean = (bronze.where(F.col(KEY).isNotNull())
             .withColumn("rn", F.row_number().over(newest)).where("rn = 1").drop("rn"))

    silver = f"{BASE}/silver"
    if DeltaTable.isDeltaTable(spark, silver):
        (DeltaTable.forPath(spark, silver).alias("t")
            .merge(clean.alias("s"), f"t.{KEY} = s.{KEY}")
            .whenMatchedUpdateAll(condition="s.loaded_at > t.loaded_at")
            .whenNotMatchedInsertAll()
            .execute())
    else:
        clean.write.format("delta").save(silver)
    print("silver rows:", spark.read.format("delta").load(silver).count())

    # GOLD: build the tables from your model here.
