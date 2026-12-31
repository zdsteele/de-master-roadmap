# Capstone: one end-to-end project on real data

Follow it step by step in the app under **Capstone project**.

**When:** after the fundamentals (the Delta Lake lessons, the Spark deep dive and the data modeling exercises).

Build one pipeline from a real, public, changing data source to tables someone could use. It has to use everything learned here:

- [ ] **Data modeling:** grain, facts, dimensions and history decided and drawn before any code
- [ ] **Ingestion:** incremental, copes with late, duplicate and changed records
- [ ] **Delta Lake:** bronze, silver and gold, with safe re-runs (MERGE), schema changes and maintenance
- [ ] **Spark:** the transformations, on the local cluster
- [ ] **Spark tuning:** read the plans and UI, fix at least one real bottleneck, record before and after
- [ ] **Orchestration:** scheduled, with dependencies, retries and backfill (Dagster or Airflow)
- [ ] **Quality and operations:** data checks, tests, and a way to know when it breaks
- [ ] **Write-up:** README with a diagram, the trade-offs you chose and one postmortem
