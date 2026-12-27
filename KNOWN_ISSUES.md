# Known issues and unverified claims (as of 2026-12-14)
Treat these as "don't fully trust yet". Move a line to the bottom section when it's resolved.

## Unverified or unrun
- **AI model review** has only been run against a local stand-in for the Anthropic API, not the live service. Its judgement is advice, not ground truth.
- **Design prompts and modeling answers** were written for this project and have not been reviewed by anyone else.
- **Model designer** drag and link interactions have not been tried by hand.
- **Most DSA problems only have ~4-5 hand-written cases**, so a wrong solution can pass them and fail on LeetCode (it happened with `merge_intervals`: 12 of 157 generated cases failed on code that passed the 5 hand-written ones). `harness.fuzz(ref, gen)` generates many extra cases from a slow, obviously-correct reference; every problem in `01_arrays_strings.py`, `02_hashmaps_sets.py` and `03_two_pointers.py` now uses it (about 150 extra cases each; the references were checked against the hand-written cases, your passing solutions, and independent textbook solutions for the ones still unsolved). Files 04-14 still have only the hand-written cases: add `fuzz` there next, starting with the files you are working in.
- **Complexity button** (files 01-03): verified on 20 stand-in solutions of known complexity and on your real solutions, plus a headless-Chrome click-through on a scratch copy. Timings cannot reliably separate O(n) from O(n log n) (cache effects make linear code look slightly superlinear), so those two are reported together; "slower than target" is only claimed when every class the data allows is above the target. Memory is `tracemalloc` (Python objects only), the returned value is not counted, and readings under 256 B are treated as noise. Inputs are worst-case-ish guesses in `01_dsa/bench_specs.py`: a solution that is only slow on an input shape those builders do not make will look faster than it is. (2026-12-19: found and fixed three such builders: `two_sum_ii` used random data with many valid pairs, so two pointers stopped early and looked O(log n); `majority_element` used only ~100 distinct values, so a hash map looked O(1) space; `can_construct` could fail early. Each spec is a guess like that, so if a verdict looks wrong, suspect the input builder first.)
- **DSA expected values (128 problems)** were written by hand and never run against independent solutions. Already found one gap: `is_subsequence` lacked cases where `s` finishes before `t` ends (fixed). Expect more of the same class: cases where the answer is decided before the input ends, and degenerate inputs.
- **Lakehouse stage 5** (Spark Declarative Pipelines, needs Spark 4.1+ and a matching Delta) and **stage 6** (Dagster, Airflow) are written but never executed. API/CLI flags in stage 5 are from memory.
- **Spark Connect client** never run (server verified listening on :15002).
- **Databricks quiz/answers/topic map** written from general platform knowledge, not the current exam guide.
- **Dashboard + practice page** were driven in headless Chrome on a scratch copy (2026-12-16). Not checked: Safari/Firefox, a very large log, or two browser tabs running problems at once.
- **Practice runner (DSA, PySpark, SQL)**: Run edits nothing in your `.py` files (it runs your code in a throw-away copy and keeps each attempt in the database); only the Save button writes to a file, after a confirm, and backs the old function up in the database. The editor holds one definition (helpers go inside it as nested functions; imports typed above it are allowed). It needs internet for the CodeMirror editor (falls back to a plain textarea). SQL needs the Postgres container and PySpark the `spark-master` container running (see the README); the Spark Run uses a local[2] driver, not the 3-worker cluster, and shows no per-case prints. Consequence: a problem solved only in the app shows as solved on the dashboard while its `.py` file is still the stub, until you click Save. If VS Code has that file open with unsaved edits, saving from the app can clash with them, so save your editor first.
- **PySpark tests** pass against my reference solutions and reject 10 wrong ones, but only on Spark 4.0.1 in local mode (`local[2]`); cluster mode (`-Cluster`) was exercised only through the lakehouse scripts.

## Known limitations of the tooling
- **No time-spent metrics on purpose.** Debug time, study hours and "slowest solves" were removed (2026-12-15): they were guesses from run timestamps, and an editor left open makes them meaningless. If you want real time tracking, it has to be a manual timer/hours field (see ideas.md).
- **"First solved" is a recorded fact** (first passing run you started), but it's when the test passed, not when you finished thinking. Problems that only ever passed during a dashboard Refresh show "before tracking".
- **Review credit** only counts a deliberate single-problem run that passes. Running a whole file doesn't count.
- **SQL history** before the `run_sql.py` logging change (2026-12-14, 23:35) wasn't recorded; Q1's first-solved time is the test run, not your actual first pass.
- **Windows-specific:** `run.ps1`/`submit.ps1` are PowerShell; the `.sh` versions are untested on this machine.
- **MinIO image:** using Chainguard's free build (unpinned `latest`); the upstream community images are no longer published. Pin a digest or switch implementation if this breaks.
- **Delta on S3** with several concurrent writers needs more than plain S3A (only single-writer was tested).

## Resolved
- 2026-12-17: the JSON/file storage in `.progress/` moved to one SQLite database (`.progress/progress.db`). The PySpark harness still appends to a text outbox because a SQLite file shared over a Docker volume is not safe; the dashboard imports it.
- 2026-12-16: markers (`# @review`, `# @hard`), pin clearing, per-case print output in the DSA harness, and the Save button.
- 2026-12-16: dashboard got a DSA practice runner, a struggled-with list, and a failed-review (lapse) rule for spaced repetition.
- 2026-12-14: SQL set moved from SQLite to PostgreSQL 17 in Docker (interview-relevant dialect).
- 2026-12-14: `run_sql.py` now logs its own results (the dashboard missed SQL work before).
- 2026-12-14: dashboard moved to the project root; shared log at `.progress/`.
- 2026-12-14: harness reports "No problem matches '…'" instead of printing zeros for a mistyped filter.
- 2026-12-14: `is_subsequence` tests extended after a LeetCode failure.
