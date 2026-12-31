# Answer your question with SQL, then prove the data can be trusted.
BASE = "/data/capstone"
KEY = "id"                                   # the same key as in silver

silver = spark.read.format("delta").load(f"{BASE}/silver")
silver.createOrReplaceTempView("silver")

spark.sql("""
    SELECT COUNT(*) AS total_rows
    FROM silver
""").show()                                  # replace with the query that answers your question

# Checks: each one stops the run with a message when something is wrong.
rows = silver.count()
assert rows > 0, "silver is empty"
assert silver.select(KEY).distinct().count() == rows, f"duplicate {KEY} values in silver"
print("all checks passed")
