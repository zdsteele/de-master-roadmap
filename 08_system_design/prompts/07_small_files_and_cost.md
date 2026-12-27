# The job got slow and expensive
A daily job took 20 minutes a year ago and now takes 3 hours. Data volume only doubled. Investigate.

## Model answer
Measure before changing anything.
1. Compare run history: input size, files read, shuffle and spill, task time distribution.
2. Common causes: **many small files** from frequent writes; a **skewed** key that grew; a full-table MERGE or scan that should prune; a join that stopped broadcasting because a table outgrew the threshold; an accidental many-to-many join.
3. Fixes to match: compaction, clustering, partition pruning in the MERGE condition, salting or AQE, filtering earlier.
4. Change one thing, record the effect, and add an alert on duration.

Adding machines first hides the cause and keeps the cost. See `04_spark_mastery` lessons 06, 07 and 09.
