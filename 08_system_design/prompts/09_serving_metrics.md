# One definition of revenue
Three teams report three different revenue numbers. Design how metrics are produced and served.

## Model answer
- Find out why they differ: refunds, time zone, currency rate date, test accounts, order versus payment date.
- Agree on one written definition with a named owner.
- Build it once in gold from a conformed model; expose it through governed views or a semantic layer.
- Dashboards read the metric and do not recalculate it.
- Test: reconcile to the finance system, and alert on drift.
- Keep lineage and version changes to the definition.

This is as much an agreement problem as a technical one; say so in the interview.
