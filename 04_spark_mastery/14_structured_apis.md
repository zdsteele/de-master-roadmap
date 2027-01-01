# 14 — DataFrames: schemas, columns, rows and the basic operations

## The book's data
The book's examples read files such as `/data/flight-data/csv/2015-summary.csv`. The authors publish them at [databricks/Spark-The-Definitive-Guide](https://github.com/databricks/Spark-The-Definitive-Guide). Put the `flight-data` folder in `spark_cluster/data/` and those paths work in this cluster as printed.

## Three structured APIs
📖 Learning Spark: [p. 43–48](/books/learning_spark#page=67)

📖 In the book: [p. 55–58](/books/spark_definitive_guide#page=55)

DataFrames, Datasets and SQL tables/views are all **immutable, lazy plans** over rows and columns. In Python there are only DataFrames (a Scala DataFrame is a `Dataset[Row]`). A **column** is a type (simple, array, map, struct, or null). A **row** is a `Row` object.

Spark has its **own type system** (part of the Catalyst engine). `df["number"] + 10` does not add in Python: it builds an expression that Spark runs on its own internal format. That is why DataFrame code is equally fast from Python and Scala, and costs none of the Java object overhead.

## Spark types
📖 In the book: [p. 58–61](/books/spark_definitive_guide#page=58)

The ones you use: `ByteType`, `ShortType`, `IntegerType`, `LongType`, `FloatType`, `DoubleType`, `DecimalType(p, s)`, `StringType`, `BinaryType`, `BooleanType`, `DateType`, `TimestampType`, and the complex ones `ArrayType`, `MapType`, `StructType` (made of `StructField(name, type, nullable)`).

Prefer `LongType` for counts and ids (overflow is silent trouble with smaller ones) and `DecimalType` for money (floats cannot hold 0.1 exactly).

## Schemas
📖 Learning Spark: [p. 50–54](/books/learning_spark#page=74)

📖 In the book: [p. 65–67](/books/spark_definitive_guide#page=65)

A schema is a `StructType`. Either the source provides it (**schema-on-read**) or you declare it. In production ETL, **declare it** for CSV and JSON: inference reads extra data, and can pick a different type when the data changes.

```python
schema = StructType([
    StructField("DEST_COUNTRY_NAME", StringType(), True),
    StructField("ORIGIN_COUNTRY_NAME", StringType(), True),
    StructField("count", LongType(), False, metadata={"hello": "world"}),
])
df = spark.read.format("json").schema(schema).load("/data/flight-data/json/2015-summary.json")
df.printSchema()
```
**Careful:** the third field says "not null", but for file sources Spark does not enforce it and usually turns it back into nullable. Never rely on `nullable=False` to protect your data; filter or check.

## Columns and expressions
📖 Learning Spark: [p. 54–58](/books/learning_spark#page=78)

📖 In the book: [p. 67–70](/books/spark_definitive_guide#page=67)

A column is a **description of a value computed per row**, not data. It only means something inside a DataFrame. `col("x")`, `column("x")` and `df["x"]` refer to one; names are resolved later, by the analyzer. Use `df["x"]` after a join when two tables share a name.

An **expression** is a set of transformations on one or more values. `expr("someCol - 5")`, `col("someCol") - 5` and `expr("someCol") - 5` build the same tree. SQL strings and DataFrame code compile to the **same logical plan**.

## Rows, and making a DataFrame by hand
📖 In the book: [p. 70–73](/books/spark_definitive_guide#page=70)

Rows have no schema of their own; values must be in schema order.

```python
df = spark.createDataFrame([("Hello", None, 1)], "some STRING, col STRING, names LONG")
```

## select, selectExpr, literals
📖 In the book: [p. 73–78](/books/spark_definitive_guide#page=73)

```python
df.select("DEST_COUNTRY_NAME", expr("DEST_COUNTRY_NAME AS destination"))
df.selectExpr("*", "(DEST_COUNTRY_NAME = ORIGIN_COUNTRY_NAME) AS withinCountry")
df.selectExpr("avg(count)", "count(distinct DEST_COUNTRY_NAME)")     # aggregate the whole table
df.select("*", lit(1).alias("One"))                                   # a constant value is a "literal"
```

## Add, rename, escape, drop, cast
📖 In the book: [p. 78–81](/books/spark_definitive_guide#page=78)

```python
df.withColumn("withinCountry", expr("ORIGIN_COUNTRY_NAME == DEST_COUNTRY_NAME"))
df.withColumnRenamed("DEST_COUNTRY_NAME", "dest")
df.drop("ORIGIN_COUNTRY_NAME")
df.withColumn("count2", col("count").cast("long"))
df.selectExpr("`This Long Column-Name` AS `new col`")      # backticks for spaces and dashes
```
Spark ignores case in column names unless `spark.sql.caseSensitive` is true.

**Going further:** each `withColumn` adds another projection to the plan. Hundreds of them in a loop make planning slow. Use one `select` or `withColumns({...})` (Spark 3.3+).

## Filter, distinct, sample, split, union
📖 Learning Spark: [p. 58–68](/books/learning_spark#page=82)

📖 In the book: [p. 81–85](/books/spark_definitive_guide#page=81)

```python
df.where(col("count") < 2).where(col("ORIGIN_COUNTRY_NAME") != "Croatia")   # chaining = AND
df.select("ORIGIN_COUNTRY_NAME").distinct()
df.sample(withReplacement=False, fraction=0.5, seed=5)
train, test = df.randomSplit([0.75, 0.25], seed=5)
df.union(newDF)
```
`filter` and `where` are the same. Chaining filters costs nothing: Spark runs them together.

**`union` matches columns by position, not by name.** Swapped columns give wrong data with no error. Use `unionByName` (with `allowMissingColumns=True` when one side lacks some).

## Sort and limit
📖 In the book: [p. 85–86](/books/spark_definitive_guide#page=85)

```python
df.orderBy(col("count").desc(), col("DEST_COUNTRY_NAME").asc()).limit(5)
```
Use `.desc()` on the column. (The book's `expr("count desc")` does **not** sort descending in current Spark: it reads as a column named `desc`.) Choose where NULLs go with `desc_nulls_last()` and friends. `sortWithinPartitions` sorts each partition only, with no shuffle.

## Repartition, coalesce, collect
📖 In the book: [p. 86–88](/books/spark_definitive_guide#page=86)

- `repartition(n)` or `repartition(col)`: a **full shuffle**, up or down, evenly spread.
- `coalesce(n)`: only **reduces**, by gluing partitions together without a shuffle. It can leave uneven partitions, and `coalesce(1)` can drag the whole upstream stage down to one task.
- `collect()` brings **everything** to the driver and can crash it. Use `take(n)`, `show`, or `limit` first. `toLocalIterator()` brings one partition at a time.

## Questions
1. Why is DataFrame code in Python as fast as in Scala?
2. You `union` two DataFrames whose columns are in a different order. What happens?
3. When would you use `repartition` and when `coalesce`?
4. Why declare a schema in production?

## Answers
1. Python only builds the plan. The work runs in the JVM on Spark's own types, whichever language described it.
2. No error: values go into the wrong columns (matched by position). Use `unionByName`.
3. `repartition` to increase the number, balance uneven data or partition by a column (it shuffles). `coalesce` to reduce the number cheaply, for example before writing fewer files.
4. Inference costs an extra read and can change types when the data changes. A declared schema is predictable.
