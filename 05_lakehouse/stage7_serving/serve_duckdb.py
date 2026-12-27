"""STAGE 7 - serving/query layer: DuckDB reading the Delta tables Spark wrote, with NO cluster.

  python -m venv .venv ; .venv\\Scripts\\activate ; pip install duckdb      (works on the host, any OS)
  python serve_duckdb.py  [path-to-stage1_cluster/data]

delta_scan() reads _delta_log directly (like any Delta reader) -> it sees exactly the committed snapshot.
Spark = write-heavy compute; DuckDB = cheap single-node reads for dashboards, tests, notebooks.
"""
import sys
from pathlib import Path

import duckdb

DATA = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent / "stage1_cluster" / "data").resolve()
con = duckdb.connect()
con.sql("INSTALL delta; LOAD delta;")
print("duckdb", duckdb.__version__)

gold = (DATA / "ex08" / "gold_device_hour").as_posix()
silver = (DATA / "ex08" / "silver").as_posix()

print("\n-- gold, served straight from the Delta table:")
con.sql(f"SELECT device, hour, events, avg_value FROM delta_scan('{gold}') ORDER BY events DESC LIMIT 5").show()

print("-- silver quality check (the verification query from ex04, in DuckDB):")
con.sql(f"""
  SELECT 'duplicate keys' AS check, COUNT(*) AS violations
  FROM (SELECT device, event_id FROM delta_scan('{silver}') GROUP BY ALL HAVING COUNT(*) > 1)
  UNION ALL SELECT 'null values', COUNT(*) FROM delta_scan('{silver}') WHERE value IS NULL
""").show()

print("-- the table's own schema + a DuckDB-native aggregate over it:")
con.sql(f"DESCRIBE SELECT * FROM delta_scan('{silver}')").show()
con.sql(f"SELECT date_trunc('minute', event_time) AS minute, COUNT(*) n, ROUND(AVG(value),2) avg_v FROM delta_scan('{silver}') GROUP BY 1 ORDER BY 1 LIMIT 5").show()

# Time travel / catalog / write support depend on the DuckDB + delta extension version - check the current docs:
#   ATTACH '<path>' AS t (TYPE delta);   -- newer releases
#   unity_catalog extension:  query unity.lake.events through the Stage-3 catalog (http://localhost:8090).
# MinIO/S3:  CREATE SECRET (TYPE s3, KEY_ID 'minioadmin', SECRET 'minioadmin', ENDPOINT 'localhost:9000', URL_STYLE 'path', USE_SSL false);
#            then delta_scan('s3://lakehouse/ex08/gold_device_hour')
