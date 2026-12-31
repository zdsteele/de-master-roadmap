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
    ("kafka_definitive_guide", "Kafka: The Definitive Guide", "Confluent", "O'Reilly book about streaming. Asks you to sign up.",
     "https://www.confluent.io/resources/ebook/kafka-the-definitive-guide/"),
    ("spark_definitive_guide", "Spark: The Definitive Guide", "Databricks", "The Spark lessons follow it, chapter by chapter. The free download is an early preview with only some chapters.",
     "https://pages.databricks.com/definitive-guide-spark.html"),
    ("big_book_of_data_engineering", "The Big Book of Data Engineering", "Databricks", "Not O'Reilly: a Databricks guide with worked examples. Asks you to sign up.",
     "https://www.databricks.com/resources/ebook/big-book-of-data-engineering"),
]


def _pdf(folder):
    return C.ROOT / "books" / folder / "book.pdf"


@bp.get("/books")
def page():
    books = [dict(folder=f, title=t, by=by, about=about, url=url, have=_pdf(f).is_file()) for f, t, by, about, url in BOOKS]
    return render_template("books.html", profile=C.PROFILE, books=books)


@bp.get("/books/<folder>")
def open_book(folder):
    if folder not in {b[0] for b in BOOKS} or not _pdf(folder).is_file():
        abort(404, description="You have not saved that book yet.")
    return send_file(_pdf(folder), mimetype="application/pdf")
