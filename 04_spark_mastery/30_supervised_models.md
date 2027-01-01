# 30 — Classification, regression and recommendation

## Classification
📖 In the book: [p. 452–454](/books/spark_definitive_guide#page=452)

**Binary** (two classes), **multiclass** (one of many), **multilabel** (several at once, which Spark does not do natively: train one model per label).

| Model | Features it copes with | Note |
|---|---|---|
| Logistic regression | millions | linear, interpretable, try it first |
| Decision tree | thousands | readable, overfits easily |
| Random forest | tens of thousands | many trees, averaged |
| Gradient-boosted trees | thousands | trees correct each other; binary only |

## Logistic regression
📖 In the book: [p. 455–458](/books/spark_definitive_guide#page=455)

`regParam` sets how strong regularization is; `elasticNetParam` mixes L2 (0) and L1 (1, which zeroes weak features). Also `maxIter`, `tol`, `weightCol`, `threshold` (trade false positives for false negatives). After fitting: `coefficients`, `intercept`, and `summary` with ROC and the objective history.

## Trees and ensembles
📖 Learning Spark: [p. 307–320](/books/learning_spark#page=331)

📖 In the book: [p. 458–462](/books/spark_definitive_guide#page=458)

`maxDepth`, `maxBins`, `impurity` (gini or entropy), `minInfoGain`, `minInstancesPerNode` limit growth. Forests add `numTrees` and `featureSubsetStrategy`; boosting adds `maxIter` and `stepSize`. XGBoost has a Spark integration.

## Naive Bayes, one-vs-rest, neural
📖 In the book: [p. 462–466](/books/spark_definitive_guide#page=462)

Naive Bayes is common for text and needs non-negative features. `OneVsRest` turns a binary classifier into a multiclass one. The multilayer perceptron is in lesson 31.

## Evaluating
📖 Learning Spark: [p. 302–306](/books/learning_spark#page=326)

📖 In the book: [p. 464–465](/books/spark_definitive_guide#page=464)

`BinaryClassificationEvaluator` (area under ROC or PR); `MulticlassClassificationEvaluator` (f1, precision, recall, accuracy). Accuracy misleads when one class is rare: with 1% fraud, "never fraud" scores 99%.

## Regression
📖 In the book: [p. 467–474](/books/spark_definitive_guide#page=467)

Predict a number. **Linear regression** shares logistic's settings; its summary gives residuals, RMSE and R². **Generalized linear regression** picks a noise family (gaussian, binomial, poisson for counts, gamma, tweedie) and a link function; limited to 4,096 features. Trees, forests and boosting work too, with variance as the split measure.

## Survival, isotonic, evaluation
📖 In the book: [p. 475–478](/books/spark_definitive_guide#page=475)

Survival (AFT) regression handles **censored** data: subjects whose outcome you never saw. Isotonic regression fits a line that only goes up. `RegressionEvaluator`: rmse, mse, r2, mae. Use `CrossValidator` with 3 or more folds.

## Recommendation: ALS
📖 In the book: [p. 479–483](/books/spark_definitive_guide#page=479)

Collaborative filtering from past behaviour alone: input is **user, item, rating**. Ratings are explicit (stars) or implicit (clicks, with `implicitPrefs=True` and `alpha`). `rank` is the size of the learned vectors; `regParam` fights overfitting; blocks control distribution (aim for one to five million ratings each).

```python
als = ALS(userCol="userId", itemCol="movieId", ratingCol="rating", coldStartStrategy="drop")
model = als.fit(training)
model.recommendForAllUsers(10)
```
**Cold start:** new users or items have no history. They get NaN, which ruins the metric during evaluation: use `drop` there, and decide a fallback in production.

## Measuring recommendations, and baskets
📖 In the book: [p. 483–486](/books/spark_definitive_guide#page=483)

RMSE like any regression, or ranking metrics (precision at k, mean average precision). **FP-Growth** finds "bought together" rules.

**Since the book:** RMSE is `RegressionEvaluator`; `RankingEvaluator` exists for DataFrames (3.0), so RDD metrics are rarely needed. The book's Python is Python 2 (`print x`).

## Questions
1. Which regularization setting would you use to drop useless features?
2. A fraud model is 99.5% accurate. Why is that not enough to know?
3. ALS reports RMSE as NaN. Why?

## Answers
1. L1: `elasticNetParam` near 1.
2. Fraud is rare, so predicting "no fraud" always scores high. Look at precision, recall or area under PR.
3. The test set has users or items unseen in training; set `coldStartStrategy="drop"` for evaluation.
