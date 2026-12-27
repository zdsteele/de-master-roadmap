# usage: ./submit.ps1 ex01_delta_basics.py [extra spark-submit args...]
param([Parameter(Mandatory=$true)][string]$Script, [Parameter(ValueFromRemainingArguments=$true)]$Rest)
docker compose exec spark-master /opt/spark/bin/spark-submit `
  --master spark://spark-master:7077 --deploy-mode client `
  --conf spark.driver.host=spark-master @Rest "/opt/work/$Script"
