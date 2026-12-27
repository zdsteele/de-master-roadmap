from pyspark.sql import functions as F
from pyspark.sql.types import LongType
from common import session, title, timed, finish

spark = session("lab08-udf")
df = spark.range(0, 2_000_000)
run = lambda d: d.write.format("noop").mode("overwrite").save()

builtin = df.select((F.col("id") * 2 + 1).alias("x"))
udf = df.select(F.udf(lambda v: v * 2 + 1, LongType())("id").alias("x"))

title("Built-in expression: stays in the JVM")
builtin.explain()
timed("built-in", lambda: run(builtin))

title("Python UDF: rows travel JVM -> Python -> JVM")
udf.explain()
timed("python udf", lambda: run(udf))
finish(spark)
