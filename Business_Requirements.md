# Executive KPI dashboard | Business requirements

**Project** — D2C ethnic-wear e-commerce · Power BI · Synthetic demonstration data

**Audience** — Business leadership and sales and marketing managers. These are proposed reporting decisions for the internship project. The data does not represent a real brand.

## Decisions the dashboard should support

| Business question | What to show | How to investigate |
|---|---|---|
| Did sales change because of order volume or basket value? | Monthly net sales, delivered orders and net average order value | Compare months and channels |
| Where do refunds reduce sales most? | Returned-order rate and refund amount | Drill into category, product and return reason |
| Which channels bring orders efficiently? | Placed orders per session and net sales per rupee of spend | Compare channels with similar cost coverage |
| How many buyers ordered again? | Repeat buyer rate and buyer counts | Compare periods of equal length |

## One-page executive view

1. Put date and acquisition channel filters at the top with a reset button. Default to the full order year and all channels.
2. Show five cards for net sales, delivered orders, net average order value, order conversion and returned-order rate.
3. Plot monthly net sales and delivered orders. Rank product categories by net sales after refunds. Include a channel table with sessions, orders, spend and sales per rupee spent.
4. Show repeat buyer rate and gross profit before returns in supporting visuals or tooltips. Display amounts in INR and give exact values on hover.
5. Use a hidden detail page for category drill-through. Show product, units sold, returned units, refund amount and return reason with a Back button. Keep the executive overview on one page.

## Filters and mobile layout

- Apply date and channel across the report. Limit category and shipping-state filters to sales and returns visuals. Traffic and spend have no category or state fields.
- On mobile, show the two main filters, cards and monthly trend first. Stack supporting visuals below. Make labels readable without hovering.
- Label the page as synthetic data. Display the latest order date and the latest return date separately.

## Refresh and acceptance checks

- Use the seven cleaned CSVs as the reporting source. Keep raw data and the adjustment log separate.
- For the planned one-step monthly workflow, use a configurable source folder and reusable transformations. After placing compatible new data in the source folder, one refresh should apply the cleaning rules and update the model. The current Python cleanup is a separate step until this workflow is implemented.
- Test with one new month. Confirm new orders appear once, existing orders retain unique IDs, late refunds update their original order month and repeating the refresh does not duplicate rows.
- Compare unfiltered values with [KPI definitions](KPI_Definitions.md). Test a single channel, reset filters, follow the detail page and return, and verify phone layout.
- Deliver the Power BI file or accessible report link, desktop and mobile screenshots, and a short guide covering filters, drill-through and refresh.
