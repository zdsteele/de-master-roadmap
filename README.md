# DE Master Roadmap

Coding interviews, SQL, PySpark, a local lakehouse, data modeling and pipeline design in one local app.

The app opens on **Start here**. The side menu has guided Delta Lake and Spark lessons (read, run, answer, tick), code problems, data modeling and pipeline design. The Delta Lake lessons follow *Delta Lake: The Definitive Guide*; download the free PDF from Databricks and save it as `books/delta_lake_definitive_guide/book.pdf` to use the "Open the book" buttons. The Spark lessons follow *Spark: The Definitive Guide* (32 lessons, every chapter); save your copy as `books/spark_definitive_guide/book.pdf`. Its page links are the PDF viewer's page numbers.

## Quick start
You need **Python 3.9+** and **Docker Desktop** (running). The first SQL or PySpark run downloads images, so it needs internet and takes a while.

```
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python start.py                   # asks for your name, then open http://127.0.0.1:5055
```
For PySpark, build the Spark image once: `cd spark_cluster` then `docker compose up -d --build spark-master`.

**Spark playground** (in the side menu) is for writing your own PySpark: press Run, see the output, then open its Spark UI. It offers made-up data, a Delta table, your own CSV, and two public datasets it downloads on request into `spark_cluster/data/external/` (never committed): New York City yellow taxi trips ([NYC TLC](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)) and riders per station in Japan ([MLIT National Land Numerical Information](https://nlftp.mlit.go.jp/ksj/gml/datalist/KsjTmplt-S12-2024.html), CC BY 4.0). To free its memory: `docker compose rm -sf spark-play`.

**Books** and **Resources** (in the side menu) list free books and free material for each data engineering skill.

**Later: cloud storage.** If local disk stops being enough, the plan is to let the playground read from cloud storage (S3 or Azure). Not built yet; `spark_cluster/work/s2_01_s3_delta.py` already practises the S3 path against a local stand-in (MinIO).

**Kaggle datasets:** paste your Kaggle API token into `secrets/kaggle_token.txt` (the `secrets/` folder is never committed or packaged), then `python tools/kaggle_data.py search <words>` and `python tools/kaggle_data.py download <owner>/<dataset>`. Files land in the Spark data folder.

The app uses these local ports, so keep them free: 5055 (the app), 4040, 7077 and 8080 (Spark cluster), 4050 (Spark UI for **Watch a table change**), 4060 (Spark playground UI), 18080 (Spark history), 55432 (PostgreSQL). **Watch a table change** keeps one Spark container, `spark-walk`, running between steps. To free its memory: `docker compose rm -sf spark-walk` in `spark_cluster`.

## Profiles
Each name gets a private copy of the practice files and progress in `profiles/<name>/`. **Write your answers there**, not in the root `01_dsa/`, `02_sql/` and `03_pyspark/` folders: those are the blank starters. To switch users, stop the dashboard and run `python start.py` again. There is no password: anyone who can use the computer can read the files.

To give the project to someone else: `python tools/package.py` writes `dist/de-practice.zip` without anyone's profile. Tested on Windows only. Only one copy can run its containers at a time on a computer, because container names and ports are fixed.

## A daily loop
1. **Solve** the problems the dashboard queues: DSA, SQL and PySpark. DSA stays a core part, not a warm-up to skip.
2. **Review** what is due. Problems you struggled with come back sooner.
3. **Learn** (30–60 minutes): open **Start here** and follow the one step it shows (Delta Lake or Spark), or pick a data model or design prompt.
4. **Explain** one thing out loud without notes.

After the fundamentals comes the [capstone](CAPSTONE.md): one end-to-end project on real data. The app has a **Capstone project** tab where you edit and run its files (saved in `profiles/<name>/capstone/`).

**Spark tuning** (side menu) runs seven slow jobs on the local cluster, one change at a time, and compares the results (`05_lakehouse/tuning.json`, `spark_cluster/work/tuning.py`).

## Planned
- **Data engineering for multimodal AI:** placeholder plan in [09_multimodal_ai](09_multimodal_ai/README.md).
- **An orchestration part:** guided lessons like the Delta and SQL ones (scheduling, dependencies, retries, backfills), building on the unrun Dagster and Airflow files in `05_lakehouse/extras/stage6_orchestration/`.

## What is here
| Folder | Contents |
|---|---|
| `00_theory/` | short notes with questions to answer aloud |
| `01_dsa/` | 212 DSA problems with tests, [ranked for data engineering](01_dsa/DE_RELEVANCE.md) |
| `02_sql/` | 111 SQL interview problems, seed data and a grader (PostgreSQL 17) |
| `03_pyspark/` | 34 PySpark problems graded on real Spark |
| `04_spark_mastery/` | Spark internals: 32 lessons following *Spark: The Definitive Guide*, 14 labs |
| `05_lakehouse/` | Delta, MinIO, catalog, streaming; failure-mode labs and a study path |
| `spark_cluster/` | The local Spark cluster everything runs on; your notebooks (`notebooks/`) and data (`data/`) |
| `06_databricks_cert/` | exam topic map and quiz |
| `07_data_modeling/` | method and 4 exercises with model answers |
| `08_system_design/` | 10 pipeline design prompts with model answers |
| `books/` | runnable setup for *Delta Lake: The Definitive Guide* |
| `dashboard/` | the app ([reference](dashboard/README.md)) |
| `tools/` | profiles, progress database, packaging |

## Model designer and AI review
Under **Data modeling**, open **Model designer**: add tables and columns, link keys on the diagram, then **Review my model** for a score, problems and fixes. It uses your own Anthropic account (paste an API key on that page, run `ant auth login`, or set `ANTHROPIC_API_KEY`) and is billed per review. Without one, **Copy prompt** gives you the design and rubric to paste into any chat assistant.

## Running things from a terminal
Work inside your profile, for example `cd profiles/<you>/01_dsa` then `python 01_arrays_strings.py`; `python run_sql.py 7` in `02_sql`; `./run.ps1 01_dataframe_basics.py` in `03_pyspark`.

## How far to trust it
See [KNOWN_ISSUES.md](KNOWN_ISSUES.md). Model answers are one reasonable design, not the only one.
