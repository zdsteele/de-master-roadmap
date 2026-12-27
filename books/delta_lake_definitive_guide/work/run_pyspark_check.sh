#!/usr/bin/env bash
# Inside the container:  bash /opt/spark/work-dir/my_work/run_pyspark_check.sh
# Same flags the book / repo README use for the PySpark shell (DELTA_PACKAGE_VERSION is set in the image, e.g. delta-spark_2.13:4.0.1)
exec "$SPARK_HOME/bin/spark-submit" --packages "io.delta:${DELTA_PACKAGE_VERSION}" \
  --conf "spark.driver.extraJavaOptions=-Divy.cache.dir=/tmp -Divy.home=/tmp" \
  --conf "spark.sql.extensions=io.delta.sql.DeltaSparkSessionExtension" \
  --conf "spark.sql.catalog.spark_catalog=org.apache.spark.sql.delta.catalog.DeltaCatalog" \
  --conf "spark.ui.enabled=false" \
  /opt/spark/work-dir/my_work/ch02_pyspark_check.py
