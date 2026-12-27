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

## Lab
`./run.ps1 08`. `BatchEvalPython` in the plan is the trip to Python. Compare the two timings.

## Questions
1. Why is a PySpark DataFrame job usually about as fast as the Scala version?
2. Why are RDD lambdas in Python slow?
3. What does Arrow change?
