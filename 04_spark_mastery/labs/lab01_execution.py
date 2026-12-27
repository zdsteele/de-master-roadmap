from pyspark.sql import functions as F
from common import session, title, finish

spark = session("lab01-execution", spark__sql__adaptive__enabled="false")
sc = spark.sparkContext

title("Transformations are lazy")
sc.setJobGroup("lab01", "lab01")
df = spark.range(0, 1_000_000, numPartitions=4).withColumn("k", F.col("id") % 10)
agg = df.filter("id % 2 = 0").groupBy("k").count()
tracker = sc.statusTracker()
print("jobs after building the query:", len(tracker.getJobIdsForGroup("lab01")))

title("An action starts a job")
agg.collect()
for job_id in sorted(tracker.getJobIdsForGroup("lab01")):
    for stage_id in sorted(tracker.getJobInfo(job_id).stageIds):
        stage = tracker.getStageInfo(stage_id)
        if stage:
            print(f"job {job_id} stage {stage_id}: {stage.numTasks} tasks")

title("The plan: Exchange marks the stage boundary")
agg.explain()
finish(spark)
