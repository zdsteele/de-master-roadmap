# Books
One sub-folder per book you work through. Each has its own runnable setup (so the book's code can be pasted in and run), a `work/` folder
mounted into the container, and `notes/` for what you learned and where the book and today's software differ.

| Book | Folder | Setup |
|---|---|---|
| *Delta Lake: The Definitive Guide* (O'Reilly) | [delta_lake_definitive_guide/](delta_lake_definitive_guide/) | Docker image from the book's repo (`delta_quickstart`) + JupyterLab |
| *Spark: The Definitive Guide* (O'Reilly) | `spark_definitive_guide/` (only your `book.pdf`) | Lessons in `04_spark_mastery/`, run on the `spark_cluster/` cluster |

**Adding a book:** copy an existing folder's layout (`README.md`, `docker-compose.yml` if it needs one, `work/`, `notes/chapter_log.md`).
**Keep the lab in mind:** `spark_cluster/` is the multi-node Spark cluster for failure-mode labs; a book's own image is better for
following that book's snippets. Where a book chapter overlaps a lab script, link them in the chapter log.

## Other free books
The dashboard's **Books** page (`dashboard/books.py`) lists these with their official links. Save a PDF as `books/<folder>/book.pdf` to read it there; PDFs are never committed. The page also has slots for PySpark course slides (`slides_*/book.pdf`), which the Spark lessons link to.

- [Trino: The Definitive Guide, 2nd edition](https://www.starburst.io/info/oreilly-trino-guide/) → `trino_definitive_guide/`
- [Apache Iceberg: The Definitive Guide](https://hello.dremio.com/wp-apache-iceberg-the-definitive-guide-reg.html) → `iceberg_definitive_guide/`
- [Kafka: The Definitive Guide](https://www.confluent.io/resources/ebook/kafka-the-definitive-guide/) → `kafka_definitive_guide/`
- [Spark: The Definitive Guide](https://pages.databricks.com/definitive-guide-spark.html) → `spark_definitive_guide/`
- [Learning Spark, 2nd edition](https://www.oreilly.com/library/view/learning-spark-2nd/9781492050032/) (paid) → `learning_spark/`
- [The Big Book of Data Engineering](https://www.databricks.com/resources/ebook/big-book-of-data-engineering) → `big_book_of_data_engineering/`
