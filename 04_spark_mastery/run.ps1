# usage:  ./run.ps1 01 [-Cluster] [-Hold 300]
#   01        lab number (labs/lab01_*.py)
#   -Cluster  submit to the 3-worker standalone cluster instead of local[2]
#   -Hold     keep the job alive N seconds so you can explore http://localhost:4040
param([Parameter(Mandatory=$true)][string]$Lab, [switch]$Cluster, [int]$Hold = 0)
$file = Get-ChildItem (Join-Path $PSScriptRoot "labs") -Filter "lab$($Lab)_*.py" | Select-Object -First 1
if (-not $file) { Write-Error "No lab '$Lab' in labs/"; exit 1 }
$master = if ($Cluster) { "spark://spark-master:7077" } else { "local[2]" }
[string[]]$services = if ($Cluster) { @("spark-master","spark-worker-1","spark-worker-2","spark-worker-3") } else { @("spark-master") }
Push-Location (Join-Path $PSScriptRoot "..\05_lakehouse\stage1_cluster")
try {
  docker compose up -d @services
  docker compose exec -T -e "HOLD=$Hold" spark-master /opt/spark/bin/spark-submit --master $master `
    --conf spark.driver.host=spark-master "/opt/spark_mastery/labs/$($file.Name)" 2>&1 |
    Where-Object { $_ -notmatch ' (INFO|WARN) |^WARNING|log4j|SLF4J|^Setting default|^Using Spark' }
} finally { Pop-Location }
