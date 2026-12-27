# Make a fragile pipeline reliable
A chain of 30 scripts runs from cron. Failures are noticed by users. Re-running after a failure sometimes duplicates data. Improve it.

## Model answer
In order of value:
1. **Idempotency:** each step overwrites a partition or MERGEs by key.
2. **Orchestration** (Airflow, Dagster or Lakeflow Jobs): explicit dependencies, retries with backoff, parameterised run dates.
3. **Observability:** freshness, volume and quality checks that alert before users notice.
4. **Quality gates:** do not publish gold if checks fail.
5. Tests and CI for transformations; configuration and secrets outside the code.
6. A runbook per alert, and a named owner.

Migrate the most painful path first instead of rewriting everything.
