"""Links to the official PySpark documentation for the PySpark problems.

Each problem lists the functions / methods worth looking up ("functions.when", "DataFrame.join", "Window.partitionBy" ...): they are names to read about,
not solutions. GENERAL are the reference pages shown on every PySpark problem. Names map to the docs by a fixed pattern (see `url`).
"""
_API = "https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/"

GENERAL = [
    ("DataFrame methods", _API + "dataframe.html"),
    ("Column methods", _API + "column.html"),
    ("All functions (pyspark.sql.functions)", _API + "functions.html"),
    ("Window", _API + "window.html"),
    ("Grouping and aggregation", _API + "grouping.html"),
    ("Data types", _API + "data_types.html"),
    ("Quickstart: DataFrame", "https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html"),
]

BY_FILE = {
    "01_dataframe_basics.py": [("How NULLs behave in Spark SQL", "https://spark.apache.org/docs/latest/sql-ref-null-semantics.html")],
    "05_performance_and_plans.py": [("Spark SQL performance tuning", "https://spark.apache.org/docs/latest/sql-performance-tuning.html")],
}

FUNCS = {
    "01_dataframe_basics.py::select_and_rename": ["DataFrame.select", "functions.concat_ws", "Column.alias"],
    "01_dataframe_basics.py::filter_not_eu": ["DataFrame.filter", "Column.isNull", "Column.eqNullSafe"],
    "01_dataframe_basics.py::tier_customers": ["DataFrame.withColumn", "functions.when", "Column.otherwise"],
    "01_dataframe_basics.py::clean_emails": ["functions.trim", "functions.lower", "functions.split", "Column.contains", "DataFrame.filter"],
    "01_dataframe_basics.py::days_to_ship": ["functions.to_date", "functions.datediff", "functions.month", "functions.dayofweek"],
    "01_dataframe_basics.py::null_report": ["functions.count", "functions.when", "functions.round", "DataFrame.unionByName"],
    "02_aggregations_joins.py::revenue_by_region": ["DataFrame.groupBy", "GroupedData.agg", "functions.sum", "functions.count", "functions.avg", "DataFrame.filter"],
    "02_aggregations_joins.py::customers_without_orders": ["DataFrame.join"],
    "02_aggregations_joins.py::orders_with_customer": ["DataFrame.join", "DataFrame.alias", "functions.coalesce"],
    "02_aggregations_joins.py::pivot_status_counts": ["DataFrame.groupBy", "GroupedData.pivot", "GroupedData.count", "DataFrame.fillna"],
    "02_aggregations_joins.py::customers_with_big_orders": ["DataFrame.join", "DataFrame.filter", "DataFrame.distinct"],
    "02_aggregations_joins.py::employees_with_manager": ["DataFrame.alias", "DataFrame.join", "functions.col"],
    "02_aggregations_joins.py::join_with_broadcast": ["functions.broadcast", "DataFrame.join", "DataFrame.explain"],
    "03_windows.py::running_total": ["Window.partitionBy", "WindowSpec.orderBy", "WindowSpec.rowsBetween", "functions.sum", "Column.over"],
    "03_windows.py::top_n_per_group": ["functions.dense_rank", "Window.partitionBy", "WindowSpec.orderBy", "Column.desc", "Column.over"],
    "03_windows.py::delta_from_previous": ["functions.lag", "Window.partitionBy", "WindowSpec.orderBy", "Column.over"],
    "03_windows.py::latest_per_key": ["functions.row_number", "Window.partitionBy", "WindowSpec.orderBy", "Column.desc"],
    "03_windows.py::longest_login_streak": ["DataFrame.dropDuplicates", "functions.row_number", "functions.date_sub", "functions.to_date", "functions.max"],
    "03_windows.py::sessionize": ["functions.lag", "functions.unix_timestamp", "functions.sum", "Window.partitionBy", "WindowSpec.orderBy"],
    "03_windows.py::pct_of_total": ["functions.sum", "Window.partitionBy", "Column.over", "functions.round"],
    "03_windows.py::dedup_null_safe": ["DataFrame.groupBy", "functions.max", "Column.isNotNull", "DataFrame.filter"],
    "03_windows.py::zoh_interval_join": ["functions.lead", "Window.partitionBy", "WindowSpec.orderBy", "DataFrame.join"],
    "03_windows.py::scd2_as_of": ["DataFrame.join", "Column.isNull", "Column.between"],
    "03_windows.py::moving_avg3": ["Window.orderBy", "WindowSpec.rowsBetween", "functions.avg", "Column.over"],
    "04_complex_types.py::explode_tags": ["functions.explode_outer", "functions.explode"],
    "04_complex_types.py::tag_summary": ["DataFrame.groupBy", "functions.collect_set", "functions.sort_array", "functions.size"],
    "04_complex_types.py::parse_json_events": ["functions.from_json", "functions.aggregate", "functions.coalesce"],
    "04_complex_types.py::struct_flatten": ["DataFrame.select", "Column.getField"],
    "04_complex_types.py::map_lookup": ["Column.getItem", "Column.cast", "functions.coalesce", "functions.lit"],
    "05_performance_and_plans.py::fewer_partitions": ["DataFrame.coalesce", "DataFrame.explain"],
    "05_performance_and_plans.py::partition_by_key": ["DataFrame.repartition", "DataFrame.explain"],
    "05_performance_and_plans.py::label_length": ["functions.length", "functions.when", "DataFrame.explain"],
    "05_performance_and_plans.py::lookup_by_id": ["DataFrameReader.parquet", "DataFrame.filter", "DataFrame.select", "DataFrame.explain"],
    "05_performance_and_plans.py::approx_distinct_users": ["functions.approx_count_distinct"],
}


def url(name):
    """'functions.when' -> its page in the API reference (the class or module name is part of the page name)."""
    return f"{_API}api/pyspark.sql.{name}.html"


def for_problem(key):
    """-> {"functions": [{name, url}], "general": [{title, url}]} for one PySpark problem key ('file::name')."""
    file = key.split("::")[0]
    return {"functions": [{"name": n, "url": url(n)} for n in FUNCS.get(key, [])],
            "general": [{"title": t, "url": u} for t, u in BY_FILE.get(file, []) + GENERAL]}
