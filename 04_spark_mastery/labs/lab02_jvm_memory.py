from pyspark import StorageLevel
from common import session, title, finish

spark = session("lab02-jvm-memory")
jvm = spark.sparkContext._jvm  # py4j handle into the driver JVM (learning only, private API)

title("The JVM behind your Python script")
runtime = jvm.java.lang.Runtime.getRuntime()
mb = 1024 * 1024
print("Java version:", jvm.java.lang.System.getProperty("java.version"))
print("max heap MB:", runtime.maxMemory() // mb)
print("unified memory estimate MB:", int((runtime.maxMemory() // mb - 300) * 0.6))

def used():
    return (runtime.totalMemory() - runtime.freeMemory()) // mb

def gc_stats():
    beans = jvm.java.lang.management.ManagementFactory.getGarbageCollectorMXBeans()
    return {b.getName(): (b.getCollectionCount(), b.getCollectionTime()) for b in beans}

title("Caching uses heap; GC cleans up")
df = spark.range(0, 3_000_000).selectExpr("id", "sha2(cast(id as string), 256) as h")
print("heap used before MB:", used())
df.persist(StorageLevel.MEMORY_AND_DISK).count()
print("heap used after cache MB:", used())
for info in spark.sparkContext._jsc.sc().getRDDStorageInfo():
    print(f"cached in memory: {info.memSize() // mb} MB, on disk: {info.diskSize() // mb} MB")
print("garbage collectors (name: (collections, total ms)):", gc_stats())
df.unpersist()
finish(spark)
