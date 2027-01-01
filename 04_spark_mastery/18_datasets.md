# 18 — Datasets (Scala and Java), and why they matter to a Python user

## What a Dataset is
📖 Learning Spark: [p. 69–75](/books/learning_spark#page=93)

📖 In the book: [p. 205–206](/books/spark_definitive_guide#page=205)

A Dataset is a DataFrame whose rows are your own class: a Scala **case class** or a Java bean. An **encoder** maps that class to Spark's internal binary format. A Scala DataFrame is just `Dataset[Row]`. **Python has no Datasets.** You still meet them when you read Scala code or a plan containing `AppendColumns` and `newInstance`.

## When to use them
📖 In the book: [p. 206–208](/books/spark_definitive_guide#page=206)

For logic you cannot express with DataFrame operations, or when you want the **compiler** to catch type errors. The price is converting each row to a JVM object. That costs less than a Python UDF, but it is real, and Spark cannot optimise inside your function.

```scala
case class Flight(DEST_COUNTRY_NAME: String, ORIGIN_COUNTRY_NAME: String, count: BigInt)
val flights = spark.read.parquet("/data/flight-data/parquet/2010-summary.parquet/").as[Flight]
flights.first.DEST_COUNTRY_NAME        // a typed field, no casting
```
Type safety protects your **code**, not your data: bad input is still bad.

## Actions, filtering, mapping, joins
📖 Learning Spark: [p. 157–167](/books/learning_spark#page=181)

📖 In the book: [p. 208–211](/books/spark_definitive_guide#page=208)

`show`, `collect`, `take` and `count` work as usual. `filter` and `map` accept ordinary functions, run on every row. For simple conditions use expressions instead, so Spark can optimise. `joinWith` returns a **pair** of objects (left, right) and keeps both types; an ordinary `join` gives you back an untyped DataFrame.

## Grouping
📖 In the book: [p. 211–212](/books/spark_definitive_guide#page=211)

`groupBy` returns a DataFrame. `groupByKey(f)` keeps the types and offers `flatMapGroups`, `mapValues`, `reduceGroups`, but the plan shows the price: Spark has to build objects and append your key as a column before it can group, where `groupBy("col")` just reads one column.

The book's advice: use Datasets **surgically**, at the start of a pipeline (parsing) or the end, and DataFrames in between.

## Questions
1. Why can Spark not optimise a `filter` that takes a function?
2. Why does Python have no Dataset API?

## Answers
1. The function is opaque bytecode. Spark cannot see which columns it uses, so it cannot push it down, prune columns or generate code for it.
2. Datasets exist to give compile-time type checking, and Python is dynamically typed.
