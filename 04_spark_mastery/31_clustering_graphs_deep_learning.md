# 31 — Clustering, graphs and deep learning

## Unsupervised learning
📖 In the book: [p. 487–488](/books/spark_definitive_guide#page=487)

No labels: find structure (groups, anomalies, topics). Harder to judge. In many dimensions data becomes sparse and distances mean less (the **curse of dimensionality**).

## Clustering
📖 In the book: [p. 488–494](/books/spark_definitive_guide#page=488)

| Model | Idea |
|---|---|
| **k-means** | assign points to the nearest of k centres, move the centres, repeat |
| **Bisecting k-means** | start with one cluster and keep splitting; often faster |
| **Gaussian mixture** | soft clusters: each point has a probability for each |

Choosing k is the hard part: try several. `initMode` defaults to k-means||, which spreads the starting centres.

## Topics: LDA
📖 In the book: [p. 494–497](/books/spark_definitive_guide#page=494)

Latent Dirichlet Allocation: each document is a mix of topics, each topic a mix of words. Turn text into counts with `CountVectorizer`, fit `LDA(k=10)`, read `describeTopics` against the vocabulary. Judge with held-out likelihood or perplexity.

## Graphs
📖 In the book: [p. 498–501](/books/spark_definitive_guide#page=498)

**Vertices** and **edges**, directed or not, both carrying data. GraphX is the old RDD library; **GraphFrames** (a separate package) uses DataFrames and works from Python. It analyses graphs; it is not a graph database.

```python
vertices = stations.withColumnRenamed("name", "id")
edges = trips.withColumnRenamed("Start Station", "src").withColumnRenamed("End Station", "dst")
g = GraphFrame(vertices, edges)          # column names id, src, dst are required
```

## Querying and motifs
📖 In the book: [p. 502–505](/books/spark_definitive_guide#page=502)

`g.vertices` and `g.edges` are ordinary DataFrames. A **subgraph** is a graph built from filtered ones. **Motif finding** searches for shapes: `g.find("(a)-[ab]->(b); (b)-[bc]->(c); (c)-[ca]->(a)")` finds triangles. Names can match the same vertex, so filter `a.id != b.id`.

## Graph algorithms
📖 In the book: [p. 505–512](/books/spark_definitive_guide#page=505)

- **PageRank:** important vertices are linked from many important ones.
- **In-degree and out-degree:** and their ratio, where journeys end against where they begin.
- **Breadth-first search:** paths between two sets of vertices.
- **Connected components** (ignores direction) and **strongly connected components** (respects it). Both are expensive and need a checkpoint directory.

## Deep learning
📖 In the book: [p. 513–516](/books/spark_definitive_guide#page=513)

Layers of weighted nodes learn features from raw images, audio and text, and keep improving with more data. Spark's part: **inference** (apply a pretrained model to many records in parallel), **transfer learning** (reuse its early layers), sometimes **training**, and always the ETL around it.

## The libraries and examples
📖 In the book: [p. 516–522](/books/spark_definitive_guide#page=516)

The book lists MLlib's multilayer perceptron, TensorFrames, BigDL, TensorFlowOnSpark, DeepLearning4J and Deep Learning Pipelines, with a flower classifier built by transfer learning and models exposed as SQL functions.

**Since the book:** most of those libraries are retired. Today inference uses **pandas UDFs** or `mapInPandas` (load the model once per worker), and distributed training uses `TorchDistributor` (Spark 3.4+) or Ray. Image loading is `spark.read.format("image")` or `binaryFile`. Treat this chapter's code as history and its three patterns as current.

## Questions
1. When would a Gaussian mixture suit you better than k-means?
2. Which graph measure would find accounts that receive money from many others?
3. In batch inference, why load the model once per partition or worker and not per row?

## Answers
1. When a point can reasonably belong partly to several groups, or clusters are stretched.
2. In-degree (or PageRank, to weight by who sends).
3. Loading is slow and large; per row it would dominate the run.
