# 11 — Tuning playbook, and what Databricks hides

## Playbook
1. Find the slowest **job**, then its slowest **stage** (Spark UI).
2. Compare median and max task: a large gap means **skew**.
3. Look at **shuffle read/write** and **spill**.
4. Look at **GC time** as a share of task time.
5. In the SQL tab, check rows and files read against what you expected.
6. Change **one** thing and measure again.

Usual order of fixes: read less, shuffle less, fix skew, fix partition counts, then add memory or machines.

| Symptom | Look at |
|---|---|
| One task much slower | skew (06) |
| All tasks slow, heavy spill | partition size (03, 07) |
| Scan reads far more than needed | filters and file layout (04, 09) |
| Many tiny tasks | partition count, small files (03, 09) |
| Driver fails | `collect`, large broadcast (02, 05) |

## Databricks
| Hidden or changed | What it is |
|---|---|
| Cluster manager | provisioned for you; on classic compute you still choose node types and autoscaling |
| **Photon** | a native C++ engine that runs supported operators outside the JVM; plans show `Photon` operators |
| **Serverless** | you do not size executors, few Spark settings can be changed, and the classic Spark UI is replaced by query profiles |
| Disk cache | keeps copies of remote files on local disks, separate from `persist()` |
| Extra defaults | optimized writes, auto compaction and clustering options, depending on the runtime and table |

Product behaviour changes often, so check the current Databricks documentation before relying on a row in that table. Partitions, shuffles, joins, skew and file layout still apply.

## Capstone
Take one slow query from lab 06 or `ex07`, and write up: the symptom, the evidence from the UI, the change, and the measured result.
