# Run inside the container to confirm the Spark + Delta path works (the book's "PySpark Shell" / "JupyterLab" interfaces use the same setup):
#   $SPARK_HOME/bin/spark-submit --packages io.delta:${DELTA_PACKAGE_VERSION} \
#     --conf spark.driver.extraJavaOptions="-Divy.cache.dir=/tmp -Divy.home=/tmp" \
#     --conf spark.sql.extensions=io.delta.sql.DeltaSparkSessionExtension \
#     --conf spark.sql.catalog.spark_catalog=org.apache.spark.sql.delta.catalog.DeltaCatalog \
#     /opt/spark/work-dir/my_work/ch02_pyspark_check.py
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
path = "/opt/spark/work-dir/my_work/tables/spark_check"          # kept on your disk: work/tables/spark_check
spark.range(5).write.format("delta").mode("overwrite").save(path)
print("ROWS", spark.read.format("delta").load(path).count(), "| Spark", spark.version)
