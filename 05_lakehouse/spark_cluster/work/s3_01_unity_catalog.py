"""STAGE 3 exercise - a real catalog.schema.table namespace via Unity Catalog OSS.

Run with the connector package (ivy dir must be writable):
  ./submit.ps1 s3_01_unity_catalog.py --packages io.unitycatalog:unitycatalog-spark_4.0_2.13:0.8.0 `
      --conf spark.jars.ivy=/tmp/.ivy2 `
      --conf spark.sql.catalog.unity=io.unitycatalog.spark.UCSingleCatalog `
      --conf spark.sql.catalog.unity.uri=http://uc:8080 --conf spark.sql.catalog.unity.token=""
Concepts: catalog -> schema -> table is just METADATA (names, schemas, storage location). Delta files stay in storage;
UC maps unity.lake.events -> a path. That mapping is what Databricks calls Unity Catalog; OSS UC exposes the same
three-level namespace over a REST API (also readable by DuckDB / Trino / other engines).
"""
from common import BASE, banner, get_spark, reset

spark = get_spark("s3-unity-catalog")
# The open-source catalog rejects s3a:// table locations, so this table stays on local disk even when stage 2 is up.
LOCAL = "/data" if BASE.startswith("s3") else BASE
reset(f"{LOCAL}/uc")

banner("1. namespace objects")
spark.sql("CREATE SCHEMA IF NOT EXISTS unity.lake")
spark.sql("SHOW CATALOGS").show()
spark.sql("SHOW SCHEMAS IN unity").show()

banner("2. external Delta table registered in the catalog (path stays in YOUR storage)")
loc = f"{LOCAL}/uc/events"
spark.sql("DROP TABLE IF EXISTS unity.lake.events")
spark.sql(f"CREATE TABLE unity.lake.events (id BIGINT, kind STRING) USING DELTA LOCATION '{loc}'")
spark.sql("INSERT INTO unity.lake.events VALUES (1,'click'),(2,'view'),(3,'buy')")
spark.sql("SELECT * FROM unity.lake.events ORDER BY id").show()
spark.sql("DESCRIBE EXTENDED unity.lake.events").show(40, truncate=False)

banner("3. LOOK / ANSWER")
print("""
  a) curl http://localhost:8090/api/2.1/unity-catalog/tables?catalog_name=unity&schema_name=lake  - find your table's storage_location.
  b) Drop the table in the catalog: do the Delta files disappear? (external vs managed tables)
  c) In stage7 query the SAME table from DuckDB through the catalog without Spark.
  d) Note: authorization is OFF. Anyone who can reach port 8090 can read/write metadata.
""")
spark.stop()
