# 08 — PySpark and the Python boundary

Your Python code talks to the driver JVM through **Py4J**. DataFrame calls build a JVM plan, so built-in functions run entirely in the JVM.

A **Python UDF** needs a Python worker process beside each executor. Rows are serialized to it and results serialized back. Spark also cannot look inside the function, so it cannot optimize through it.

| Option | Data transfer | Use when |
|---|---|---|
| Built-in functions / SQL | none | always, if possible |
| pandas (vectorized) UDF | Arrow batches | you need Python libraries |
| Plain Python UDF | row values, pickled by default | last resort |

`toPandas()` and `collect()` bring everything to the driver.

Python worker memory is **outside** the JVM heap, so UDF-heavy jobs may need more memory overhead.

## What the book says happens to a Python UDF
📖 Learning Spark: [p. 113–116](/books/learning_spark#page=137)

📖 In the book: [p. 118–123](/books/spark_definitive_guide#page=118)

Spark serializes your function on the driver and ships it to every executor. A Scala or Java UDF then runs inside the JVM (small cost, though it misses code generation). A **Python** UDF makes Spark start a Python process on the worker, serialize every row out of the JVM, run the function row by row, and bring the results back. The cost is the serialization, and Spark cannot manage the Python process's memory, so it competes with the JVM for the machine's RAM.

The book's advice: write heavy UDFs in Scala or Java and call them from Python (`spark.udf.registerJavaFunction`). Hive UDFs can also be used after `enableHiveSupport()`.

## Python and R in the ecosystem chapter
📖 Learning Spark: [p. 354–356](/books/learning_spark#page=378)

📖 In the book: [p. 524–527](/books/spark_definitive_guide#page=524). PySpark specifics and pandas.

**Since the book:** pandas (vectorized) UDFs arrived in 2.3; `applyInPandas` and `mapInPandas` process whole groups or batches; Spark 3.5 added Arrow-optimized Python UDFs and Python table functions (UDTFs); and the pandas API on Spark (`pyspark.pandas`) exists since 3.2.

## Lab
`./run.ps1 08`. `BatchEvalPython` in the plan is the trip to Python. Compare the two timings.

## Questions
1. Why is a PySpark DataFrame job usually about as fast as the Scala version?
2. Why are RDD lambdas in Python slow?
3. What does Arrow change?
