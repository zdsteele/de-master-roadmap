# E-commerce orders
An online shop sells products. An order has several lines, can use one coupon, and ships to one address. Customers change subscription plan over time. Finance wants revenue by day, product category, country and the plan the customer had **when they ordered**.

Design the model: grain, fact and dimension tables, keys, and how you keep plan history.

## Model answer
**Grain:** one row per order line.

| Table | Key columns |
|---|---|
| `fact_order_line` | `order_id`, `line_no`, `date_key`, `product_key`, `customer_key`, `geo_key`, `quantity`, `gross_amount`, `discount_amount`, `net_amount` |
| `dim_date` | one row per day |
| `dim_product` | `product_key`, `product_id`, name, category |
| `dim_customer` (type 2) | `customer_key`, `customer_id`, plan, country, `valid_from`, `valid_to`, `is_current` |
| `dim_geo` | shipping country, region, city |

- `order_id` stays on the fact as a **degenerate dimension**.
- The coupon applies to the order, so **allocate** it across lines; storing it on every line would double count.
- Pick `customer_key` at load time: the version where `order_date >= valid_from` and `order_date < valid_to`. Half-open ranges avoid matching two versions.
- Keep the shipping country separate from the customer's home country.

**Trade-off:** looking up the surrogate key at load keeps queries simple, but a late-arriving dimension change means re-pointing fact rows.
