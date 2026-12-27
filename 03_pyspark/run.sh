#!/usr/bin/env bash
# usage (from profiles/<you>/03_pyspark): ./run.sh 01_dataframe_basics.py [filter] ; set CLUSTER=1 to use the 3-worker cluster
here="$(cd "$(dirname "$0")" && pwd)"
case "$here" in
  */profiles/*/03_pyspark) root="${here%/profiles/*}"; name="${here#"$root"/profiles/}"; name="${name%/03_pyspark}" ;;
  *) echo "Run this from your own copy: profiles/<your-name>/03_pyspark (create it with: python start.py)"; exit 1 ;;
esac
cd "$root/05_lakehouse/stage1_cluster" || exit 1
master="local[2]"; [ -n "$CLUSTER" ] && master="spark://spark-master:7077"
docker compose exec -T spark-master /opt/spark/bin/spark-submit --master "$master" \
  --conf spark.driver.host=spark-master --conf spark.ui.enabled=true "/opt/profiles/$name/03_pyspark/$1" ${2:+"$2"} 2>&1 \
  | grep -v -E ' (INFO|WARN) |^WARNING|log4j|SLF4J|^Setting default|^Using Spark'
