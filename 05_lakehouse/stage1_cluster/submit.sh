#!/usr/bin/env bash
# usage: ./submit.sh ex01_delta_basics.py [extra spark-submit args...]
script="$1"; shift
docker compose exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 --deploy-mode client \
  --conf spark.driver.host=spark-master "$@" "/opt/work/${script}"
