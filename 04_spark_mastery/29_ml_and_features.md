# 29 — Machine learning in Spark: the workflow and feature engineering

As a data engineer you will mostly **build the data that feeds models**. That is what this lesson is for.

## The kinds of problem
📖 Learning Spark: [p. 285–289](/books/learning_spark#page=309)

📖 In the book: [p. 395–400](/books/spark_definitive_guide#page=395)

📖 Course slides: [MLlib, p. 22–33](/books/slides_mllib#page=22)

| Task | Predicts or finds |
|---|---|
| Classification (supervised) | a category |
| Regression (supervised) | a number |
| Recommendation | what a user may like |
| Unsupervised | structure: clusters, anomalies, topics |
| Graph analytics | patterns in relationships |

## The process
📖 In the book: [p. 400–403](/books/spark_definitive_guide#page=400)

Collect, clean, engineer features, train, **evaluate on data the model did not see**, use. Keep three sets: **training**, **validation** (to choose hyperparameters) and **test** (touched once). A model that only fits its training data is **overfitting**.

## MLlib and its building blocks
📖 In the book: [p. 404–407](/books/spark_definitive_guide#page=404)

Use Spark for ML when the data preparation or the training will not fit on one machine. It does not serve low-latency predictions by itself. Use `pyspark.ml` (DataFrames); `pyspark.mllib` (RDDs) is legacy.

| Term | What it does |
|---|---|
| **Transformer** | `transform(df)`: adds a column |
| **Estimator** | `fit(df)`: learns from data and returns a transformer (a model) |
| **Evaluator** | scores predictions |
| **Pipeline** | chains the stages |

Algorithms want a label of type double and a **vector** of features (dense, or sparse when mostly zeros).

## A whole pipeline
📖 Learning Spark: [p. 289–302](/books/learning_spark#page=313)

📖 In the book: [p. 407–418](/books/spark_definitive_guide#page=407)

```python
train, test = df.randomSplit([0.7, 0.3])
form = RFormula()                                  # turns columns into features and label
lr = LogisticRegression(labelCol="label", featuresCol="features")
pipeline = Pipeline(stages=[form, lr])
params = (ParamGridBuilder()
          .addGrid(form.formula, ["lab ~ . + color:value1", "lab ~ . + color:value1 + color:value2"])
          .addGrid(lr.elasticNetParam, [0.0, 0.5, 1.0])
          .addGrid(lr.regParam, [0.1, 2.0]).build())          # 12 combinations
tvs = TrainValidationSplit(estimator=pipeline, estimatorParamMaps=params,
                           evaluator=BinaryClassificationEvaluator(), trainRatio=0.75)
model = tvs.fit(train)
model.write().overwrite().save("/tmp/model")
```
Split **before** fitting anything, so nothing leaks from the test set. (The book's evaluator reads the `prediction` column; the default `rawPrediction` is better for area under ROC.)

**Deployment choices:** score offline in batch; precompute results into a key-value store; persist and serve elsewhere; or score a stream.

## Feature engineering
📖 In the book: [p. 419–426](/books/spark_definitive_guide#page=419)

Shapes each task needs: label plus vector (supervised); user, item, rating (recommendation); vector (unsupervised); vertices and edges (graphs). `RFormula` handles the common case. `SQLTransformer` runs a `SELECT ... FROM __THIS__` as a stage. `VectorAssembler` joins columns into one vector and appears in nearly every pipeline. Drop or fill NULLs first.

Careful: numbers that are really categories (store ID 3) are treated as ordered unless you make them strings or index them.

## Numbers
📖 In the book: [p. 427–432](/books/spark_definitive_guide#page=427)

| Tool | Does |
|---|---|
| `Bucketizer` | bins by borders you give (cover the whole range with ±infinity) |
| `QuantileDiscretizer` | bins by quantiles learned from data |
| `StandardScaler` | unit standard deviation (centering is off by default, as it destroys sparsity) |
| `MinMaxScaler`, `MaxAbsScaler` | into a range |
| `ElementwiseProduct`, `Normalizer` | weight each element; scale each row to unit norm |

## Categories
📖 In the book: [p. 433–437](/books/spark_definitive_guide#page=433)

`StringIndexer` maps strings to numbers (by frequency) and by default **fails on an unseen value** (`handleInvalid="skip"` or `"keep"`). `IndexToString` maps back. `VectorIndexer` finds categorical positions inside a vector. `OneHotEncoder` stops the model reading an order into the numbers.

## Text
📖 In the book: [p. 437–445](/books/spark_definitive_guide#page=437)

`Tokenizer` / `RegexTokenizer` → `StopWordsRemover` → `NGram` → `CountVectorizer` (keeps a vocabulary) or `HashingTF` (no vocabulary, not reversible) → `IDF` (down-weights common words). `Word2Vec` gives words vectors that reflect meaning.

## Reducing and custom transformers
📖 In the book: [p. 446–451](/books/spark_definitive_guide#page=446)

`PCA` compresses features; `PolynomialExpansion` and `Interaction` make new ones (beware the explosion); `ChiSqSelector` keeps features related to the label. Fitted transformers can be saved and loaded. A custom one can plug into a pipeline.

**Since the book:** `OneHotEncoder` is now an estimator (`fit` first); Python can write its own `Transformer`; `VarianceThresholdSelector` and `UnivariateFeatureSelector` replace much of `ChiSqSelector`. For Python feature logic at scale, pandas UDFs are the usual tool.

## Questions
1. Transformer or estimator: `Tokenizer`, `StringIndexer`, `VectorAssembler`, `StandardScaler`?
2. Why must you split the data before fitting a scaler?
3. Your pipeline crashes in production on a new country code. What setting was missing?

## Answers
1. Transformer, estimator, transformer, estimator.
2. Otherwise statistics from the test data leak into training and the score is too good.
3. `handleInvalid` on the `StringIndexer`.
