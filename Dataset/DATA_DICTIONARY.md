# E-commerce Executive KPI Dashboard — Synthetic Dataset

## Dataset status
All records are synthetic and generated for learning/demo purposes. They are NOT real client or brand data.

## Coverage
- Calendar period: 1 Jan 2025 to 31 Dec 2025
- Currency: INR
- Main entities: customers, products, orders, order items, returns, daily website traffic, daily marketing spend

## Files
- customers.csv: customer profile and signup attributes
- products.csv: product catalogue, category, list price and unit cost
- orders.csv: one row per order, channel, status, discount and order totals
- order_items.csv: one row per product line in an order
- returns.csv: returned order lines and refund amounts
- website_traffic_daily.csv: daily sessions and funnel counts by acquisition channel; orders reconcile to orders.csv by date and channel
- marketing_spend_daily.csv: daily marketing spend by channel

## Suggested relationships
- customers.customer_id -> orders.customer_id (one-to-many)
- orders.order_id -> order_items.order_id (one-to-many)
- products.product_id -> order_items.product_id (one-to-many)
- orders.order_id -> returns.order_id (one-to-many)
- products.product_id -> returns.product_id (one-to-many)
- website_traffic_daily and marketing_spend_daily can be related to a Date table and channel dimension.

## KPI definitions to agree before dashboarding
- Gross merchandise value (GMV): sum of order_items net_sales_inr before returns; label carefully because discounts are already deducted.
- Net sales after refunds: delivered-order sales less refund_amount_inr. Exclude cancelled orders from realised sales.
- Orders: count of distinct orders; define whether to include only delivered or all non-cancelled orders.
- Average order value (AOV): realised sales divided by eligible orders, using the same order-status definition.
- Website conversion rate: total orders / total sessions, aggregated over the selected date/channel context.
- Return rate: returned orders / delivered orders, or returned units / sold units; choose and label one definition.
- Gross profit before returns: order revenue less cost_of_goods_inr for eligible orders.
- Marketing ROAS: attributable channel revenue / marketing spend. This dataset does not contain true attribution, so treat channel-level ROAS as indicative only.

## Important modelling notes
- orders.csv has one row per order; order_items.csv has multiple rows per order.
- Do not sum order-level revenue after joining it directly to order_items without controlling for duplication.
- Returns occur after the order date; use return_date for refund timing or order_date for cohort attribution, and state which is used.
- website_traffic_daily.csv orders are reconciled to orders.csv by date and channel.
