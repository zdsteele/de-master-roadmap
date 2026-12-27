# Subscriptions and monthly recurring revenue
A software company has accounts that start, upgrade, downgrade, pause and cancel. Leadership wants monthly recurring revenue (MRR) and its movement: new, expansion, contraction, churn.

Design the model and say how each movement is derived.

## Model answer
- **Source of truth:** `fact_subscription_event`, one row per change.
- **Reporting table:** `fact_mrr_monthly` (periodic snapshot), one row per account per month: `account_key`, `month_key`, `mrr`, `prior_mrr`, `movement`, `movement_amount`.

| Movement | Rule |
|---|---|
| new | `prior_mrr = 0` and `mrr > 0`, never paid before |
| reactivation | same, but paid before |
| expansion | `mrr > prior_mrr > 0` |
| contraction | `0 < mrr < prior_mrr` |
| churn | `mrr = 0` and `prior_mrr > 0` |

- MRR is **semi-additive**: add it across accounts, never across months.
- Generate a row for churned months too; otherwise the churn row does not exist to count.
- Normalise annual contracts to a monthly value.
- Check every month: `prior total + movements = current total`.
