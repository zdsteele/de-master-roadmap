"""The Books page: free books offered by their publishers' sponsors. A PDF you save as books/<folder>/book.pdf gets an "Open my copy" button."""
from flask import Blueprint, abort, render_template, send_file

import config as C
import learn

bp = Blueprint("books", __name__)

# folder, title, who gives it away, what you get, link   (all official pages; PDFs are never committed: see .gitignore)
BOOKS = [
    ("delta_lake_definitive_guide", "Delta Lake: The Definitive Guide", "Databricks", "The whole book, direct PDF. The Delta Lake lessons follow it.", learn.BOOK_URL),
    ("trino_definitive_guide", "Trino: The Definitive Guide, 2nd edition", "Starburst", "O'Reilly book about querying data where it lives. Asks you to sign up.",
     "https://www.starburst.io/info/oreilly-trino-guide/"),
    ("iceberg_definitive_guide", "Apache Iceberg: The Definitive Guide", "Dremio", "O'Reilly book about the other big table format. Asks you to sign up.",
     "https://hello.dremio.com/wp-apache-iceberg-the-definitive-guide-reg.html"),
    ("kafka_definitive_guide", "Kafka: The Definitive Guide", "Confluent", "O'Reilly book about streaming. Asks you to sign up. The Kafka live lab links to its pages; the free early release has only two chapters.",
     "https://www.confluent.io/resources/ebook/kafka-the-definitive-guide/"),
    ("spark_definitive_guide", "Spark: The Definitive Guide", "Databricks", "The Spark lessons follow it, chapter by chapter. The free download is an early preview with only some chapters.",
     "https://pages.databricks.com/definitive-guide-spark.html"),
    ("learning_spark", "Learning Spark, 2nd edition", "O'Reilly", "Covers Spark 3.0. The Spark lessons link to its pages.",
     "https://www.oreilly.com/library/view/learning-spark-2nd/9781492050032/"),
    ("big_book_of_data_engineering", "The Big Book of Data Engineering", "Databricks", "Not O'Reilly: a Databricks guide with worked examples. Asks you to sign up.",
     "https://www.databricks.com/resources/ebook/big-book-of-data-engineering"),
]

# Slides from a PySpark training course shared on GitHub. No licence is given, so the PDFs stay on this computer like the books.
SLIDES_URL = "https://github.com/rameshvunna/PySpark/blob/master/"
SLIDES = [(folder, title, "GitHub", about, SLIDES_URL + name) for folder, title, about, name in [
    ("slides_spark_basics", "Slides: Spark basics", "Architecture, DataFrames, lazy evaluation and the Spark UI.", "1_Spark_Basics.pdf"),
    ("slides_rdd", "Slides: RDDs and shared variables", "Transformations, actions, persistence, broadcast and accumulators.", "2_PySparkCoreAPI.pdf"),
    ("slides_spark_sql", "Slides: Spark SQL", "How a query is planned, DataFrame operations, joins and data sources.", "3_PySparkSQL.pdf"),
    ("slides_mllib", "Slides: MLlib", "Machine learning ideas, transformers, estimators and pipelines.", "4_PySparkMLlib.pdf"),
    ("slides_streaming", "Slides: Streaming", "The old DStreams API and Structured Streaming.", "6_PySparkStructuredStreaming.pdf"),
    ("slides_performance", "Slides: Spark performance", "Jobs, stages, shuffles and picking the right operator.", "Spark-Performance.pdf"),
    ("slides_file_formats", "Slides: Hadoop file formats", "Parquet, ORC, Avro and compression.", "Hadoop-File-Formats.pdf"),
    ("slides_jupyter_windows", "Slides: PySpark and Jupyter on Windows", "An old setup guide (Java 8, Spark 2.3). Your cluster does not need it.",
     "Pyspark-JupyterNotebooks-Windows-Setup.pdf"),
]]


def _pdf(folder):
    return C.ROOT / "books" / folder / "book.pdf"


@bp.get("/books")
def page():
    def cards(rows):
        return [dict(folder=f, title=t, by=by, about=about, url=url, have=_pdf(f).is_file()) for f, t, by, about, url in rows]
    return render_template("books.html", profile=C.PROFILE, books=cards(BOOKS), slides=cards(SLIDES))


@bp.get("/books/<folder>")
def open_book(folder):
    if folder not in {b[0] for b in BOOKS + SLIDES} or not _pdf(folder).is_file():
        abort(404, description="You have not saved that book yet.")
    return send_file(_pdf(folder), mimetype="application/pdf")
