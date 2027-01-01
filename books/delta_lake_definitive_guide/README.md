# Delta Lake: The Definitive Guide — companion setup

The book (ch.2, "Installing Delta Lake") says the **Delta Lake Docker image is the preferred way to run every code snippet**: it bundles Python
(delta-rs `deltalake`), Rust, PySpark/Apache Spark, JupyterLab, Polars, DataFusion and ROAPI. This folder sets that image up exactly as the book
describes and adds the small fixes needed today.

## What was set up (verified on this machine, 2026-12-15)
| Piece | Detail |
|---|---|
| Image | Docker Hub `deltaio/delta-docker:4.0.1` (Spark 4.0.1, Delta 4.0.1, `deltalake` 1.4.0, JupyterLab, Polars, ROAPI, Rust) — **same Spark/Delta as the lab cluster**, so behaviour is comparable |
| Name | tagged **`delta_quickstart`**, so the book's command `docker run --name delta_quickstart --rm -it --entrypoint bash delta_quickstart` works verbatim |
| One addition | **pandas** (`Dockerfile`). Chapter 2's Python snippet does `import pandas`, but the image doesn't include it (the repo's own table lists Pandas as "x") |
| Size | ~4.9 GB (it includes Spark, Rust toolchain, R). First pull takes a few minutes |
| Python in image | 3.10.12 as `python3`; you run as user `NBuser`; work dir `/opt/spark/work-dir` |

The book also allows building the image from the GitHub repo (`docker build -t delta_quickstart -f Dockerfile .` in a clone of
`delta-io/delta-docker`). I used the prebuilt Hub image instead — same content, no 20-minute build. Other tags exist (4.0.0 … 4.4.0); change with
`DELTA_DOCKER_TAG=4.3.1` / `--build-arg TAG=...`. Check https://hub.docker.com/r/deltaio/delta-docker for newer ones.

## First-time setup
```powershell
cd books\delta_lake_definitive_guide
docker pull deltaio/delta-docker:4.0.1
docker build -t delta_quickstart --build-arg TAG=4.0.1 .      # adds pandas on top; keeps the book's image name
```

## Use it (pick the interface the chapter uses)
| Book interface | How |
|---|---|
| **bash shell** (ch.2 "Run Docker Container") | `.\shell.ps1`  (= the book's command + your `work/` folder mounted) |
| **Python / delta-rs** | in that shell: `python3`, or `python3 /opt/spark/work-dir/my_work/ch02_python_quickstart.py` |
| **JupyterLab** | `.\jupyter.ps1`, then open the `http://127.0.0.1:8888/lab?token=...` URL it prints (open `quickstart.ipynb` first) |
| **PySpark shell** | in the bash shell: `$SPARK_HOME/bin/pyspark --packages io.delta:${DELTA_PACKAGE_VERSION} --conf spark.driver.extraJavaOptions="-Divy.cache.dir=/tmp -Divy.home=/tmp" --conf spark.sql.extensions=io.delta.sql.DeltaSparkSessionExtension --conf spark.sql.catalog.spark_catalog=org.apache.spark.sql.delta.catalog.DeltaCatalog` |
| **Scala shell, Delta Rust API, ROAPI** | the image has them; follow the repo README sections (https://github.com/delta-io/delta-docker) when the book reaches those chapters. Not exercised here yet |

(bash/macOS-style: `./shell.sh`, `./jupyter.sh`. `docker compose run --rm shell` / `docker compose up jupyter` also work.)
Your files: `work/` on Windows = `/opt/spark/work-dir/my_work` in the container. **A table written under `/tmp` disappears when the container exits.**
Write tables under `my_work/tables/...` to keep them and open `_delta_log/*.json` straight from Windows (`work/tables/` is git-ignored).

## Verified
* `ch02_python_quickstart.py` — the book's Chapter 2 snippet, typed as printed — runs unchanged and creates a real Delta table (v0 + v1 append).
* `run_pyspark_check.sh` + `ch02_pyspark_check.py` — Spark 4.0.1 resolves the Delta package from Maven, writes and reads a table; files appear on your disk.
* JupyterLab starts in ~10 s and answers on `http://127.0.0.1:8888` (HTTP 302 to the token login). Bound to localhost only.
* **Not run:** the Scala shell, the Rust crate in `rs/`, ROAPI, and the book's later chapters. I only had the pages on Chapter 2 (the first ~3 pages).

## Port note
JupyterLab uses 8888–8889. If something else owns them, change the `-p` mapping in `jupyter.ps1`.

## How this fits with the rest of the project
* Use **this** for following the book chapter by chapter (and the delta-rs / Polars / Rust views of the same table).
* Use `spark_cluster/` for the failure-mode labs (streaming checkpoints, watermarks, dedup, full refresh, skipping/spill) — multi-node cluster, MinIO, catalog.
* Both run Spark 4.0.1 / Delta 4.0.1, so you can run a book example here and the matching lab script there and compare `_delta_log` files.
* Log what the book says vs what you see in `notes/chapter_log.md`.
