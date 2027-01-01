# Pipeline design practice
Ten prompts, each with a model answer. Practise them at http://127.0.0.1:5055/build.

## Run it like an interview (30 minutes)
1. **Clarify** (5 min): volume, freshness, consumers, correctness, budget.
2. **Estimate** (3 min): events per second, size per day.
3. **Draw** (10 min): source → ingestion → storage layers → serving.
4. **Stress it** (10 min): duplicates, late data, schema change, backfill, failure and re-run, cost.
5. **Summarise** (2 min): the main trade-off and what you would change at 10× volume.

A model answer is one reasonable design, not the only one. What matters is whether you can say **why**.

## Reading
[library/](library/README.md): a data engineering interview guide and the System Design Primer.
