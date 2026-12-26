# Day 2 | E-commerce data quality

Synthetic data for dashboard practice. All 5,200 orders and 2,200 customer records were retained.

## Signup dates

2,345 orders preceded the recorded signup date of 1,272 customers. The synthetic
generator sampled these dates independently. Assuming registration by the first order,
we used each affected customer's earliest order date as a proxy for signup.
The saved files contain 0 orders before signup. Only the customer CSV changed.

See [adjustment log](Signup_Date_Adjustments.csv) for both dates.
Avoid interpreting adjusted dates as observed acquisition dates or using them to measure
time to first purchase. Reassess this rule for businesses that allow guest checkout.

## Coverage

Orders span 01 Jan 2025 to 31 Dec 2025.
16 returns occurred after the last order date.
Extend the Power BI calendar through 23 Jan 2026 for refund reporting.

| Table | Rows |
|---|---:|
| customers | 2,200 |
| products | 180 |
| orders | 5,200 |
| order_items | 9,267 |
| returns | 342 |
| website_traffic_daily | 1,825 |
| marketing_spend_daily | 1,825 |

## Validation results

| Check | Exceptions |
|---|---:|
| customers missing values | 0 |
| customers duplicate rows | 0 |
| products missing values | 0 |
| products duplicate rows | 0 |
| orders missing values | 0 |
| orders duplicate rows | 0 |
| order_items missing values | 0 |
| order_items duplicate rows | 0 |
| returns missing values | 0 |
| returns duplicate rows | 0 |
| website_traffic_daily missing values | 0 |
| website_traffic_daily duplicate rows | 0 |
| marketing_spend_daily missing values | 0 |
| marketing_spend_daily duplicate rows | 0 |
| Repeated customer_id | 0 |
| Repeated order_id | 0 |
| Repeated product_id | 0 |
| Repeated return_id | 0 |
| Unknown order customers | 0 |
| Unknown item products | 0 |
| Unknown item orders | 0 |
| Orders without items | 0 |
| Returns without matching order and product | 0 |
| Returns before order | 0 |
| Returns on orders without delivered status | 0 |
| order_revenue_inr mismatches | 0 |
| order_cost_inr mismatches | 0 |
| total_items mismatches | 0 |
| traffic duplicate date/channel pairs | 0 |
| spend duplicate date/channel pairs | 0 |
| Traffic order count differences | 0 |
| Orders before adjusted signup | 0 |
| Orders before signup after reloading CSV | 0 |

Run `py Data_Processing/clean_dataset.py` from the project root with pandas installed. Each run rebuilds the outputs from Dataset. Load only Cleaned_Dataset into Power BI.
