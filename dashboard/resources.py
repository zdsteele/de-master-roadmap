"""The Resources page: free material for each skill a senior data engineer is expected to have, roughly in the order to learn them."""
from flask import Blueprint, render_template

import config as C

bp = Blueprint("resources", __name__)

# (skill, what "senior" looks like, where to practise in this app or "", [(name, link, what it is)])
AREAS = [
    ("SQL and databases", "Explain why a query is slow, and design indexes and transactions on purpose.", "SQL lessons and Code problems", [
        ("PostgreSQL tutorial and manual", "https://www.postgresql.org/docs/current/tutorial.html", "The official docs. Read the chapters on indexes, transactions and EXPLAIN."),
        ("Use The Index, Luke", "https://use-the-index-luke.com/", "Free web book on SQL indexing."),
        ("CMU Database Group lectures", "https://www.youtube.com/@CMUDatabaseGroup", "Free university lectures: how databases work inside."),
        ("Berkeley CS 186", "https://cs186berkeley.net/", "Another free database course, with notes."),
    ]),
    ("Python", "Write tested, readable code that other people can change.", "Code problems", [
        ("The Python Tutorial", "https://docs.python.org/3/tutorial/", "Official, start to finish."),
        ("pytest documentation", "https://docs.pytest.org/en/stable/getting-started.html", "How to test your pipelines' code."),
    ]),
    ("Data modeling", "Choose a model for the questions people will ask, and defend the trade-offs.", "Data modeling and Model designer", [
        ("Kimball dimensional modeling techniques", "https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/",
         "The reference list for facts, dimensions and slowly changing dimensions."),
        ("dbt: how we structure our projects", "https://docs.getdbt.com/best-practices/how-we-structure/1-guide-overview", "Layering models in a real warehouse."),
    ]),
    ("Spark", "Read the Spark UI and fix skew, shuffles, spill and small files.", "Spark deep dive, Spark tuning, Spark playground", [
        ("Spark SQL performance tuning", "https://spark.apache.org/docs/latest/sql-performance-tuning.html", "Official guide: joins, partitions, adaptive execution."),
        ("Spark Structured Streaming guide", "https://spark.apache.org/docs/latest/streaming/index.html", "Official streaming guide."),
        ("The Internals of Spark SQL", "https://books.japila.pl/spark-sql-internals/", "Free deep reference on what happens under the hood."),
    ]),
    ("Lakehouse and table formats", "Run tables in production: compaction, retention, concurrency, schema changes.", "Delta Lake lessons and Books", [
        ("Delta Lake documentation", "https://docs.delta.io/", "Official docs."),
        ("Apache Iceberg documentation", "https://iceberg.apache.org/docs/latest/", "The other major table format."),
        ("Lakehouse paper (CIDR 2021)", "https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf", "Why the lakehouse design exists."),
    ]),
    ("Streaming", "Reason about ordering, late data, exactly-once and backpressure.", "Delta Lake lessons 8 and 9", [
        ("Apache Kafka documentation", "https://kafka.apache.org/documentation/", "Official. Start with the design section."),
        ("Confluent Developer courses", "https://developer.confluent.io/courses/", "Free video courses on Kafka."),
    ]),
    ("Orchestration", "Pipelines that are safe to rerun, backfill cleanly and alert the right person.", "", [
        ("Apache Airflow documentation", "https://airflow.apache.org/docs/apache-airflow/stable/", "The most common orchestrator."),
        ("Dagster University", "https://courses.dagster.io/", "Free courses around data assets."),
    ]),
    ("Cloud and Databricks", "Pick services and sizes, and explain what they cost.", "Spark deep dive lesson 12", [
        ("Microsoft Learn: data engineering", "https://learn.microsoft.com/en-us/training/career-paths/data-engineer", "Free Azure learning paths."),
        ("Azure Databricks documentation", "https://learn.microsoft.com/en-us/azure/databricks/", "Official docs."),
        ("AWS Well-Architected: data analytics", "https://docs.aws.amazon.com/wellarchitected/latest/analytics-lens/analytics-lens.html", "Design questions that apply on any cloud."),
    ]),
    ("Docker, Git, Terraform, CI/CD", "Ship changes through review and automation, never by hand.", "", [
        ("Docker: get started", "https://docs.docker.com/get-started/", "Images, containers, volumes, Compose."),
        ("Pro Git", "https://git-scm.com/book/en/v2", "The whole book, free."),
        ("Terraform tutorials", "https://developer.hashicorp.com/terraform/tutorials", "Infrastructure as code."),
        ("GitHub Actions documentation", "https://docs.github.com/en/actions", "Automated tests and deploys."),
        ("The Missing Semester (MIT)", "https://missing.csail.mit.edu/", "Shell, debugging and everyday tools."),
    ]),
    ("Computers and networking", "Know whether a problem is CPU, memory, disk or network.", "", [
        ("Operating Systems: Three Easy Pieces", "https://pages.cs.wisc.edu/~remzi/OSTEP/", "Free textbook: processes, memory, files."),
        ("High Performance Browser Networking", "https://hpbn.co/", "Free book; the first chapters explain latency, TCP and TLS."),
    ]),
    ("Quality, governance and reliability", "Catch bad data before users do, and know who may see what.", "", [
        ("Great Expectations documentation", "https://docs.greatexpectations.io/docs/home/", "Data tests."),
        ("dbt data tests", "https://docs.getdbt.com/docs/build/data-tests", "Tests that live next to the models."),
        ("Unity Catalog (open source)", "https://docs.unitycatalog.io/", "Permissions and catalogs."),
        ("Google SRE books", "https://sre.google/books/", "Monitoring, on-call and postmortems."),
    ]),
    ("System design and senior judgement", "Design a whole platform, write it down, and say what you would not build.", "Pipeline design", [
        ("MapReduce paper", "https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/", "Where shuffle-based processing comes from."),
        ("Azure Architecture Center: data", "https://learn.microsoft.com/en-us/azure/architecture/data-guide/", "Reference designs and trade-offs."),
    ]),
    ("Courses that tie it together", "Build one project end to end.", "", [
        ("Data Engineering Zoomcamp", "https://github.com/DataTalksClub/data-engineering-zoomcamp", "Free project-based course."),
    ]),
    ("Beyond senior: the papers", "Know why the tools are built this way, so you can judge a new one in an afternoon.", "", [
        ("Spark: Resilient Distributed Datasets", "https://www.usenix.org/system/files/conference/nsdi12/nsdi12-final138.pdf", "The paper Spark started from."),
        ("The Google File System", "https://research.google/pubs/the-google-file-system/", "Storage spread across many machines."),
        ("Spanner", "https://research.google/pubs/spanner-googles-globally-distributed-database-2/", "Consistency across the whole planet."),
        ("The Dataflow Model", "https://research.google/pubs/the-dataflow-model-a-practical-approach-to-balancing-correctness-latency-and-cost-in-massive-scale-unbounded-out-of-order-data-processing/",
         "Event time, watermarks and late data, explained properly."),
        ("Delta Lake paper (VLDB 2020)", "https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf", "How the transaction log gives ACID on cheap storage."),
    ]),
    ("Beyond senior: deep courses and source code", "Build pieces of the systems yourself, and contribute to them.", "", [
        ("MIT 6.5840 Distributed Systems", "https://pdos.csail.mit.edu/6.824/", "Lectures and labs: consensus, replication, fault tolerance."),
        ("Readings in Database Systems (the Red Book)", "http://www.redbook.io/", "The classic ideas, with commentary."),
        ("Jepsen analyses", "https://jepsen.io/analyses", "How real databases break under failure."),
        ("Contributing to Apache Spark", "https://spark.apache.org/contributing.html", "Read the source, then fix something."),
    ]),
]


@bp.get("/resources")
def page():
    return render_template("resources.html", profile=C.PROFILE, areas=AREAS)
