# 15 — Working with data types: booleans, numbers, strings, dates, nulls, nested data

## Where to look things up
📖 Learning Spark: [p. 48–50](/books/learning_spark#page=72)

📖 In the book: [p. 89–91](/books/spark_definitive_guide#page=89)

Functions live in `pyspark.sql.functions`; column methods on `Column`; special groups on `df.stat` (statistics) and `df.na` (missing values). Learn where to look rather than memorising. `lit(5)` turns a Python value into a Spark value.

## Booleans and filters
📖 In the book: [p. 91–94](/books/spark_definitive_guide#page=91)

```python
price = col("UnitPrice") > 600
desc_ = instr(col("Description"), "POSTAGE") >= 1
df.where(col("StockCode").isin("DOT")).where(price | desc_)
df.where("InvoiceNo <> 536365")
```
In Python use `&`, `|`, `~` with **parentheses around each comparison**, never `and` / `or` / `not`. Chain `.where()` for AND; OR must be in one expression.

Comparing with NULL gives NULL, which a filter treats as false. So `col("a") != "x"` silently drops rows where `a` is NULL. For a comparison that counts NULL as a value use `col("a").eqNullSafe("hello")` (SQL: `IS NOT DISTINCT FROM`).

## Numbers
📖 In the book: [p. 94–98](/books/spark_definitive_guide#page=94)

```python
df.select((pow(col("Quantity") * col("UnitPrice"), 2) + 5).alias("realQuantity"))
df.select(round(lit("2.5")), bround(lit("2.5")))      # 3.0 and 2.0: half-up vs half-to-even
df.stat.corr("Quantity", "UnitPrice")
df.describe()                                          # count, mean, stddev, min, max
df.stat.approxQuantile("UnitPrice", [0.5], 0.05)       # median within an error bound
df.stat.crosstab("StockCode", "Quantity"); df.stat.freqItems(["StockCode"])
```
`monotonically_increasing_id()` gives ids that are **unique and increasing but not consecutive** (the partition number is in the high bits), and they change if partitioning changes. It is not a row number. Random functions are not repeatable across retries unless the input order is fixed.

## Strings and regular expressions
📖 In the book: [p. 98–103](/books/spark_definitive_guide#page=98)

```python
initcap(c); lower(c); upper(c); ltrim(c); rtrim(c); trim(c)
lpad(lit("HELLO"), 3, " ")                               # "HEL": shorter than the string cuts from the right
regexp_replace(col("Description"), "BLACK|WHITE|RED", "COLOR")
regexp_extract(col("Description"), "(BLACK|WHITE|RED)", 1)
translate(col("Description"), "LEET", "1337")            # character for character
locate("WHITE", col("Description")) > 0                  # or col.contains("WHITE")
```
Regular expressions are **Java** regex. Columns can be built from a list: `df.select(*[locate(c.upper(), col("Description")).cast("boolean").alias("is_" + c) for c in colors])`.

## Dates and timestamps
📖 In the book: [p. 103–108](/books/spark_definitive_guide#page=103)

```python
df.select(current_date(), current_timestamp())
date_add(col("today"), 5); date_sub(col("today"), 5)
datediff(end, start)          # days
months_between(end, start)
to_date(lit("2017-12-11"), "yyyy-dd-MM")          # 11 November... say the format, do not guess
to_timestamp(col("date"), "yyyy-dd-MM")
```
The book's main warning: with the wrong assumption about format, some rows fail and others **parse into the wrong date** (day and month swapped). Always give the format. Set the zone you mean with `spark.sql.session.timeZone`.

**Since the book:** timestamps have microsecond precision (the book says seconds). Format letters changed in Spark 3.0. Spark 4.0 turns **ANSI mode** on by default: a bad date, a bad cast, a number overflow or a divide by zero now **raises an error** instead of returning NULL. Use `try_cast`, `try_to_timestamp` or `try_divide` when you want NULL back.

## Missing values
📖 In the book: [p. 108–111](/books/spark_definitive_guide#page=108)

Represent missing data as NULL, not empty strings: Spark can optimise NULLs.

```python
coalesce(col("Description"), col("CustomerID"))      # first non-null
df.na.drop()                      # drop rows with any null
df.na.drop("all", subset=["StockCode", "InvoiceNo"])
df.na.fill({"StockCode": 5, "Description": "No Value"})
df.na.replace([""], ["UNKNOWN"], "Description")
```
SQL also has `ifnull`, `nvl`, `nvl2`, `nullif`. As the book warns, a schema's `nullable=False` is **not enforced**.

## Structs, arrays, maps
📖 Learning Spark: [p. 138–144](/books/learning_spark#page=162)

📖 In the book: [p. 111–116](/books/spark_definitive_guide#page=111)

```python
cx = df.select(struct("Description", "InvoiceNo").alias("complex"))
cx.select("complex.Description"); cx.select("complex.*")

words = split(col("Description"), " ")
df.select(words[0], size(words), array_contains(words, "WHITE"))
df.withColumn("word", explode(words))          # one row per element

m = create_map(col("Description"), col("InvoiceNo"))
df.select(m.alias("m")).selectExpr("m['WHITE METAL LANTERN']")
df.select(m.alias("m")).selectExpr("explode(m)")     # columns key, value
```
`explode` **drops** rows whose array is empty or NULL; `explode_outer` keeps them.

## JSON in a column
📖 In the book: [p. 116–118](/books/spark_definitive_guide#page=116)

```python
get_json_object(col("jsonString"), "$.myJSONKey.myJSONValue[1]")
json_tuple(col("jsonString"), "myJSONKey")          # one level only
to_json(struct("InvoiceNo", "Description"))
from_json(col("newJSON"), schema)                    # needs a schema
```
**Since the book:** Spark 4.0 adds a `VARIANT` type (`parse_json`) for semi-structured data without a fixed schema.

## User-defined functions
📖 Learning Spark: [p. 113–116](/books/learning_spark#page=137)

📖 In the book: [p. 118–123](/books/spark_definitive_guide#page=118). The Python cost is covered in the Python boundary lesson.

```python
def power3(x): return float(x) ** 3
power3udf = udf(power3, DoubleType())                  # DataFrame use
spark.udf.register("power3py", power3, DoubleType())   # SQL use
```
Declare the return type and return exactly that type: a mismatch gives **NULL, not an error**. Return `None` for no value, and handle `None` input. A built-in function is always better: Spark can optimise it and no data leaves the JVM.

## Questions
1. `df.where(col("country") != "Japan")` returns fewer rows than you expect. Why?
2. Your dates parse without errors but some months look wrong. What happened and what fixes it?
3. A UDF declared `DoubleType` returns Python ints. What do you see?
4. What is the difference between `explode` and `explode_outer`?

## Answers
1. Rows where `country` is NULL give NULL for the comparison and are dropped. Add `| col("country").isNull()`, or use `~col("country").eqNullSafe("Japan")`.
2. The format was assumed. Day-month and month-day both parse when the day is 12 or less. Give the format explicitly to `to_date` or `to_timestamp`.
3. NULL in every row, with no error.
4. `explode` removes rows whose array is empty or NULL; `explode_outer` keeps them with a NULL element.
