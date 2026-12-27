"""Shared helpers for every exercise. Runs on the driver (inside spark-master)."""
import json
import os
import shutil
import time
import urllib.request

from pyspark.sql import SparkSession

BASE = os.environ.get("LAKE_BASE", "/data")      # Stage 2 swaps this for s3a://lakehouse


def get_spark(app, **conf):
    b = SparkSession.builder.appName(app)
    for k, v in conf.items():
        b = b.config(k.replace("__", "."), v)      # shuffle__partitions -> shuffle.partitions (use dict-unpack for full keys)
    spark = b.getOrCreate()
    spark.sparkContext.setLogLevel("WARN")
    return spark


def reset(*paths):
    """Delete tables/checkpoints under /data (local) or s3a://lakehouse (MinIO). Never point this at anything else."""
    for p in paths:
        if p.startswith("/data") and os.path.exists(p):
            shutil.rmtree(p)
        elif p.startswith("s3a://lakehouse"):
            sp = SparkSession.getActiveSession()
            hp = sp._jvm.org.apache.hadoop.fs.Path(p)
            hp.getFileSystem(sp._jsc.hadoopConfiguration()).delete(hp, True)


def fs_list(spark, path):
    """List a directory/prefix through the Hadoop FileSystem API (works for local and s3a)."""
    hp = spark._jvm.org.apache.hadoop.fs.Path(path)
    fs = hp.getFileSystem(spark._jsc.hadoopConfiguration())
    print(f"  {path}")
    for st in sorted(fs.listStatus(hp), key=lambda s: s.getPath().getName()):
        print(f"     {'d' if st.isDirectory() else '-'} {st.getPath().getName():<60} {st.getLen():>9} B")


def banner(title):
    print("\n" + "=" * 8 + f" {title} " + "=" * max(4, 70 - len(title)))


def tree(path, max_files=40):
    """Print a directory tree with sizes - use it to LOOK at _delta_log and checkpoint dirs."""
    n = 0
    for root, dirs, files in os.walk(path):
        dirs.sort()
        depth = root[len(path):].count(os.sep)
        print("  " * depth + (os.path.basename(root) or root) + "/")
        for f in sorted(files):
            if f.startswith(".") or f.endswith(".crc"):
                continue
            n += 1
            if n <= max_files:
                print("  " * (depth + 1) + f"{f}  ({os.path.getsize(os.path.join(root, f))} B)")
    if n > max_files:
        print(f"  ... {n - max_files} more files")


def delta_log(table_path, versions=None):
    """Summarise each commit in _delta_log: which actions it contains (add/remove/metaData/commitInfo)."""
    log = os.path.join(table_path, "_delta_log")
    for f in sorted(x for x in os.listdir(log) if x.endswith(".json")):
        v = int(f.split(".")[0])
        if versions and v not in versions:
            continue
        acts = {}
        info = ""
        for line in open(os.path.join(log, f)):
            a = json.loads(line)
            k = next(iter(a))
            acts[k] = acts.get(k, 0) + 1
            if k == "commitInfo":
                info = a[k].get("operation", "")
        print(f"  v{v:<3} {info:<22} {acts}")


def cat(path, limit=1500):
    print(open(path).read()[:limit])


# ---------- Spark UI REST helpers (driver UI, port 4040) ----------
def _ui(spark, endpoint):
    base = spark.sparkContext.uiWebUrl
    app = spark.sparkContext.applicationId
    return json.load(urllib.request.urlopen(f"{base}/api/v1/applications/{app}/{endpoint}", timeout=10))


def scan_metrics(spark, label=""):
    """Print file-related metrics of the most recent SQL execution - confirms data skipping / pruning."""
    time.sleep(1.5)                                   # let the UI listener catch up
    try:
        # the endpoint's default page is only 20 executions, so ask for many
        execs = sorted(_ui(spark, "sql?details=true&planDescription=false&offset=0&length=1000"), key=lambda e: -e["id"])
        for ex in execs:                              # newest execution that actually contains a file scan
            scans = [n for n in ex["nodes"] if n["nodeName"].lower().startswith("scan parquet")]   # not Delta's own file-index scan
            if scans:
                break
        else:
            print(f"  [{label}] no scan node found"); return
        print(f"  [{label}] SQL execution {ex['id']}")
        for node in scans:
            for m in node.get("metrics", []):
                if any(w in m["name"].lower() for w in ("file", "prun", "skipp", "number of output rows", "size of files")):
                    print(f"     {node['nodeName'][:30]:<30} {m['name']:<34} {m['value']}")
    except Exception as e:                            # UI API is best-effort
        print("  (could not read UI metrics:", e, ")")


_last_spill = [0, 0]


def spill_report(spark, label=""):
    """Spill since the previous call (memory = deserialised size spilled, disk = bytes written to local disk)."""
    time.sleep(1.5)
    stages = _ui(spark, "stages")
    mem = sum(s.get("memoryBytesSpilled", 0) for s in stages)
    disk = sum(s.get("diskBytesSpilled", 0) for s in stages)
    dm, dd = mem - _last_spill[0], disk - _last_spill[1]
    _last_spill[:] = [mem, disk]
    print(f"  [{label}] spill since last report: memory={dm/1e6:.1f} MB  disk={dd/1e6:.1f} MB")
    return dm, dd
