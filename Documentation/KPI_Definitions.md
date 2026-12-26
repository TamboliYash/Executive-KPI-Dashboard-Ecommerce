# Executive KPI dashboard | KPI definitions

**Reference period** — 1 January to 31 December 2025 by order date. All channels, synthetic data, INR. Reference values were calculated from the seven cleaned CSVs.

## Counting rules

- A placed order includes every status, including later cancellations. Only delivered orders contribute to sales, delivered buyer counts and product costs.
- Attribute refunds to the original order date and channel. Include the 16 later returns in January 2026 linked to 2025 orders. Use the return date for a separate refund activity view. The last recorded return is 23 January 2026.
- Use one row per order for headline amounts. Use order items for product breakdowns, with refunds matched by order and product. Summing an order total once per item would overstate revenue.
- Recalculate ratios from filtered totals. Return blank for zero denominators. Round only for display.

## KPI reference

| KPI | Calculation in the selected period and channel | Full-year reference |
|---|---|---:|
| Net sales | Delivered revenue after discounts less linked refunds | ₹17,389,109.55 |
| Delivered orders | Distinct delivered order IDs | 4,032 |
| Net average order value | Net sales / delivered orders, including orders with refunds | ₹4,312.78 |
| Order conversion rate | Placed orders / sessions × 100 | 1.11% |
| Returned-order rate | Distinct delivered orders with a return / delivered orders × 100 | 8.48% |
| Repeat buyer rate | Customers with at least two delivered orders / customers with at least one delivered order × 100 | 64.93% |
| Gross profit before returns | Delivered revenue after discounts less delivered product costs, before refunds | ₹8,218,504.74 |
| Marketing efficiency ratio | Net sales / total marketing spend | 7.96× |
| Paid Social ROAS estimate | Paid Social net sales / Paid Social spend | 3.76× |

## Reconciliation for Power BI

| Check | Source values |
|---|---|
| Order statuses | 4,032 delivered + 516 shipped + 343 processing + 309 cancelled = 5,200 placed |
| Net sales | ₹18,186,752.45 delivered revenue − ₹797,642.90 refunds |
| Gross profit before returns | ₹18,186,752.45 delivered revenue − ₹9,968,247.71 product costs |
| Conversion | 5,200 placed orders / 467,474 sessions |
| Returns | 342 distinct returned orders / 4,032 delivered orders |
| Repeat buyers | 1,198 repeat buyers / 1,845 delivered buyers |
| Marketing efficiency | ₹17,389,109.55 net sales / ₹2,183,746.34 spend |
| Paid Social | (₹4,889,532.50 delivered revenue − ₹197,409.00 refunds) / ₹1,247,112.32 spend |

## Implementation notes

- Use orders.csv for status, order date, customer, channel, order_revenue_inr and order_cost_inr. Discount is already included in order revenue. Use returns.csv for refund_amount_inr and distinct returned order IDs.
- Use website_traffic_daily.csv for sessions and placed orders. Its order count reconciles with orders.csv. Count orders from one source only. Sessions lack individual IDs, so conversion measures orders per session.
- Use marketing_spend_daily.csv for spend_amount. The Paid Social estimate assumes channel assignment is a proxy for ad attribution. It cannot establish incremental ad impact. Hide it when Paid Social is excluded.
- Count repeat buyers by customer_id within the selected window. The 1,272 adjusted signup dates are estimates, so avoid using them to infer time to first purchase.
- Share date and channel dimensions across orders, traffic and spend. Keep category and state filters off traffic and spend ratios. Include dates through the latest refund in the calendar.
