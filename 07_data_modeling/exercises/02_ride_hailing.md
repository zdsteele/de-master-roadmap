# Ride hailing
A trip is requested, matched to a driver, picked up, completed or cancelled, then paid. Operations wants time-to-match and time-to-pickup. Finance wants revenue. Drivers move between cities.

Design the model. Which fact table types do you need?

## Model answer
Two facts, because the questions have different grains.

- **`fact_trip` (accumulating snapshot), one row per trip:** `requested_at`, `matched_at`, `picked_up_at`, `completed_at`, `cancelled_at`, `rider_key`, `driver_key`, `pickup_zone_key`, `dropoff_zone_key`, `status`, durations. The row is updated as milestones arrive (MERGE).
- **`fact_payment` (transaction), one row per payment event:** charges, refunds and tips, with `trip_id`.

Dimensions: `dim_driver` (type 2 for home city and vehicle class), `dim_rider`, `dim_zone`, `dim_date`, `dim_time`.

- Never put payment amounts on the trip row and also join to payments: several payments per trip would **fan out** and inflate revenue.
- Milestones can arrive out of order, so MERGE must not overwrite a value with NULL or move a status backwards.
- Keep the raw events in bronze so the snapshot can be rebuilt.
