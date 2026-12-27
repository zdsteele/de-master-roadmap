# usage:  ./run.ps1 01_dataframe_basics.py [problem-name-filter] [-Cluster]
# Runs inside the Docker Spark container (host has Java 8; Spark 4 needs 17). Default = local[2] in the driver container
# (fast start). -Cluster = submit to the real 3-worker standalone cluster instead.
# The cluster must be up first:  cd ../05_lakehouse/stage1_cluster ; docker compose up -d
param([Parameter(Mandatory=$true)][string]$Script, [string]$Filter = "", [switch]$Cluster)
$master = if ($Cluster) { "spark://spark-master:7077" } else { "local[2]" }
if ($PSScriptRoot -notmatch '^(.*)[\\/]profiles[\\/]([^\\/]+)[\\/]03_pyspark$') {
  Write-Error "Run this from your own copy: profiles\<your-name>\03_pyspark (create it with: python start.py)"; exit 1
}
$root, $name = $Matches[1], $Matches[2]
Push-Location (Join-Path $root "05_lakehouse\stage1_cluster")
try {
  $args2 = @("compose","exec","-T","spark-master","/opt/spark/bin/spark-submit","--master",$master,"--conf","spark.driver.host=spark-master","--conf","spark.ui.enabled=true","/opt/profiles/$name/03_pyspark/$Script")
  if ($Filter) { $args2 += $Filter }
  docker @args2 2>&1 | Where-Object { $_ -notmatch ' (INFO|WARN) |^WARNING|log4j|SLF4J|^Setting default|^Using Spark' }
} finally { Pop-Location }
