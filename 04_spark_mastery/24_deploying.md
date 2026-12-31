# 24 — Deploying Spark

## On premises or cloud
📖 In the book: [p. 285–287](/books/spark_definitive_guide#page=285)

**On premises:** full control of hardware, but a fixed size (too small for big jobs or idle the rest of the time), and you run the storage, backups and disaster recovery yourself.

**Cloud:** elastic, a different machine type per job, cheap durable object storage. The key idea: **separate compute from storage** (S3, Azure Blob, GCS) and start a cluster per workload, rather than copying a fixed Hadoop cluster onto virtual machines. Databricks is one managed service built this way.

## Standalone
📖 In the book: [p. 287–289](/books/spark_definitive_guide#page=287)

Spark's own lightweight manager; only runs Spark. The best place to start.

```bash
$SPARK_HOME/sbin/start-master.sh                    # prints spark://HOST:7077, web UI on 8080
$SPARK_HOME/sbin/start-worker.sh spark://HOST:7077
```
Scripts `start-all.sh` / `stop-all.sh` use SSH and a list of worker hosts. This is what your local Docker cluster is.

(The book's `start-slave.sh` and `conf/slaves` are now `start-worker.sh` and `conf/workers`.)

## YARN
📖 In the book: [p. 289–291](/books/spark_definitive_guide#page=289)

Hadoop's scheduler. `--master yarn`; Spark finds it through `HADOOP_CONF_DIR`, which also holds `hdfs-site.xml` and `core-site.xml`. In cluster mode the driver lives inside YARN, so libraries must be shipped with the job (`--jars`). Good next to HDFS; awkward in the cloud.

## Mesos
📖 In the book: [p. 291–292](/books/spark_definitive_guide#page=291)

A general data-centre manager. **Removed in Spark 4.0**; read it only as history. Today the third choice is **Kubernetes** (`--master k8s://...`), which the book does not cover: the driver and executors run as pods from a container image.

## Security and networking
📖 In the book: [p. 292–293](/books/spark_definitive_guide#page=292)

Authentication, encryption in transit and TLS are configuration, mostly done around Spark. Network settings matter for unusual topologies, not as a first performance step.

## Sharing a cluster
📖 In the book: [p. 293–295](/books/spark_definitive_guide#page=293)

- **Static:** each application gets a fixed maximum for its whole life (`--total-executor-cores`, `spark.cores.max`).
- **Dynamic allocation:** executors are added while tasks queue and released when idle (`spark.dynamicAllocation.enabled`). Shuffle files must survive executor removal, so it needs an **external shuffle service** (or, on newer Spark, `spark.dynamicAllocation.shuffleTracking.enabled`).
- Inside one application: the FAIR scheduler.

Also plan for: different Spark versions per team, keeping logs and event logs, and a shared **metastore** so applications see the same tables.

## Questions
1. Why is a fixed cluster with HDFS a poor use of the cloud?
2. Why does dynamic allocation need an external shuffle service or shuffle tracking?

## Answers
1. Compute and storage scale together and you pay for idle machines. With object storage you can create and destroy compute per job.
2. A removed executor would take its shuffle files with it, and later stages would have to recompute them.
