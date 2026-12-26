import pandas as pd
from pathlib import Path

# Set project directory
project_path = Path(__file__).resolve().parent.parent

# Use cleaned dataset
dataset_path = project_path / "Cleaned_Dataset"

# Load all seven datasets
customers = pd.read_csv(dataset_path / "customers.csv")

products = pd.read_csv(dataset_path / "products.csv")

orders = pd.read_csv(dataset_path / "orders.csv")

order_items = pd.read_csv(dataset_path / "order_items.csv")

returns = pd.read_csv(dataset_path / "returns.csv")

traffic = pd.read_csv(
    dataset_path / "website_traffic_daily.csv"
)

marketing = pd.read_csv(
    dataset_path / "marketing_spend_daily.csv"
)

# Display dataset information
print("=" * 60)
print("EXECUTIVE KPI DASHBOARD - DATA LOADING")
print("=" * 60)

print("Total Customers:", len(customers))
print("Total Products:", len(products))
print("Total Orders:", len(orders))
print("Total Order Items:", len(order_items))
print("Total Returns:", len(returns))
print("Total Traffic Records:", len(traffic))
print("Total Marketing Records:", len(marketing))

# Check order status distribution
print("\n" + "=" * 60)
print("ORDER STATUS DISTRIBUTION")
print("=" * 60)

print(orders["order_status"].value_counts())
# ==========================================
# SALES AND ORDER KPIs
# ==========================================

print("\n" + "=" * 60)
print("SALES AND ORDER KPIs")
print("=" * 60)

# Filter delivered orders
delivered_orders = orders[
    orders["order_status"] == "Delivered"
]

# Calculate delivered revenue
total_revenue = delivered_orders[
    "order_revenue_inr"
].sum()

# Calculate refunds linked to delivered orders
valid_returns = returns[
    returns["order_id"].isin(delivered_orders["order_id"])
]

total_refunds = valid_returns["refund_amount_inr"].sum()

# KPI 1: Net Sales
net_sales = total_revenue - total_refunds

# KPI 2: Total Delivered Orders
total_delivered_orders = delivered_orders["order_id"].nunique()

# KPI 3: Average Order Value
average_order_value = net_sales / total_delivered_orders

# KPI 4: Conversion Rate
total_sessions = traffic["sessions"].sum()

total_placed_orders = orders["order_id"].nunique()

conversion_rate = (
    total_placed_orders / total_sessions
) * 100

# Display results
print(f"Delivered Revenue: INR {total_revenue:,.2f}")
print(f"Total Refunds: INR {total_refunds:,.2f}")
print(f"Net Sales: INR {net_sales:,.2f}")
print(f"Delivered Orders: {total_delivered_orders:,}")
print(f"Average Order Value: INR {average_order_value:,.2f}")
print(f"Total Sessions: {total_sessions:,}")
print(f"Total Placed Orders: {total_placed_orders:,}")
print(f"Conversion Rate: {conversion_rate:.2f}%")
# ==========================================
# CUSTOMER AND RETURN KPIs
# ==========================================

print("\n" + "=" * 60)
print("CUSTOMER AND RETURN KPIs")
print("=" * 60)

# KPI 5: Return Rate
returned_orders = valid_returns["order_id"].nunique()

return_rate = (
    returned_orders / total_delivered_orders
) * 100

# KPI 6: Repeat Buyer Rate
customer_order_count = delivered_orders.groupby(
    "customer_id"
)["order_id"].nunique()

total_buyers = len(customer_order_count)

repeat_buyers = (customer_order_count > 1).sum()

repeat_buyer_rate = (
    repeat_buyers / total_buyers
) * 100

print(f"Returned Orders: {returned_orders:,}")
print(f"Return Rate: {return_rate:.2f}%")
print(f"Total Buyers: {total_buyers:,}")
print(f"Repeat Buyers: {repeat_buyers:,}")
print(f"Repeat Buyer Rate: {repeat_buyer_rate:.2f}%")


# ==========================================
# PROFITABILITY AND MARKETING KPIs
# ==========================================

print("\n" + "=" * 60)
print("PROFITABILITY AND MARKETING KPIs")
print("=" * 60)

# KPI 7: Gross Profit Before Returns
total_cost = delivered_orders["order_cost_inr"].sum()

gross_profit = total_revenue - total_cost

# KPI 8: Marketing Efficiency Ratio
total_marketing_spend = marketing["spend_amount"].sum()

marketing_efficiency = net_sales / total_marketing_spend

# KPI 9: Paid Social ROAS Estimate
paid_social_orders = delivered_orders[
    delivered_orders["channel"] == "Paid Social"
]

paid_social_revenue = paid_social_orders[
    "order_revenue_inr"
].sum()

paid_social_refunds = valid_returns[
    valid_returns["order_id"].isin(
        paid_social_orders["order_id"]
    )
]["refund_amount_inr"].sum()

paid_social_net_sales = (
    paid_social_revenue - paid_social_refunds
)

paid_social_spend = marketing[
    marketing["channel"] == "Paid Social"
]["spend_amount"].sum()

paid_social_roas = paid_social_net_sales / paid_social_spend

# Display results
print(f"Total Product Cost: INR {total_cost:,.2f}")
print(f"Gross Profit Before Returns: INR {gross_profit:,.2f}")
print(f"Marketing Spend: INR {total_marketing_spend:,.2f}")
print(f"Marketing Efficiency Ratio: {marketing_efficiency:.2f}x")
print(f"Paid Social Net Sales: INR {paid_social_net_sales:,.2f}")
print(f"Paid Social Spend: INR {paid_social_spend:,.2f}")
print(f"Paid Social ROAS Estimate: {paid_social_roas:.2f}x")
# ==========================================
# EXPORT KPI SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("EXPORTING KPI SUMMARY")
print("=" * 60)

# Create output folder
output_path = project_path / "Output"
output_path.mkdir(exist_ok=True)

# Create KPI summary
kpi_summary = pd.DataFrame({
    "KPI_Name": [
        "Net Sales",
        "Delivered Orders",
        "Average Order Value",
        "Conversion Rate",
        "Return Rate",
        "Repeat Buyer Rate",
        "Gross Profit Before Returns",
        "Marketing Efficiency Ratio",
        "Paid Social ROAS Estimate"
    ],

    "KPI_Value": [
        round(net_sales, 2),
        total_delivered_orders,
        round(average_order_value, 2),
        round(conversion_rate, 2),
        round(return_rate, 2),
        round(repeat_buyer_rate, 2),
        round(gross_profit, 2),
        round(marketing_efficiency, 2),
        round(paid_social_roas, 2)
    ],

    "Unit": [
        "INR",
        "Orders",
        "INR",
        "Percentage",
        "Percentage",
        "Percentage",
        "INR",
        "Times",
        "Times"
    ]
})

# Export CSV file
kpi_summary.to_csv(
    output_path / "KPI_Summary.csv",
    index=False
)

# Display summary
print(kpi_summary.to_string(index=False))

print("\nKPI Summary exported successfully!")
print("File location:", output_path / "KPI_Summary.csv")
