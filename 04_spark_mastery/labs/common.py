"""Shared helpers for the labs."""
import os
import time

from pyspark.sql import SparkSession


def session(name, **conf):
    builder = SparkSession.builder.appName(name)
    for key, value in conf.items():
        builder = builder.config(key.replace("__", "."), value)
    spark = builder.getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    return spark


def title(text):
    print(f"\n=== {text} ===")


def timed(label, action):
    start = time.perf_counter()
    result = action()
    print(f"{label}: {time.perf_counter() - start:.2f}s")
    return result


def finish(spark):
    """Keep the UI at http://localhost:4040 up for HOLD seconds, then stop."""
    hold = int(os.environ.get("HOLD", "0"))
    if hold:
        print(f"\nUI is live at http://localhost:4040 for {hold}s (Ctrl+C to end early)", flush=True)
        time.sleep(hold)
    spark.stop()
