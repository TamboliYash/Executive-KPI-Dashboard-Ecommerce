import pandas as pd
from pathlib import Path

# Automatically locate the Dataset folder
dataset_path = Path(__file__).resolve().parent.parent / "Dataset"

files = [
    "customers.csv",
    "products.csv",
    "orders.csv",
    "order_items.csv",
    "returns.csv",
    "website_traffic_daily.csv",
    "marketing_spend_daily.csv"
]

print("=" * 60)
print("ECOMMERCE DATASET INSPECTION")
print("=" * 60)

for file in files:
    df = pd.read_csv(dataset_path / file)

    print(f"\nDataset: {file}")
    print("-" * 40)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Column Names:", list(df.columns))
    print("Missing Values:", df.isnull().sum().sum())
    print("Duplicate Rows:", df.duplicated().sum())

# ==========================================
# PRIMARY AND FOREIGN KEY VALIDATION
# ==========================================

customers = pd.read_csv(dataset_path / "customers.csv")
products = pd.read_csv(dataset_path / "products.csv")
orders = pd.read_csv(dataset_path / "orders.csv")
order_items = pd.read_csv(dataset_path / "order_items.csv")
returns = pd.read_csv(dataset_path / "returns.csv")

print("\n" + "=" * 60)
print("PRIMARY KEY VALIDATION")
print("=" * 60)

print("Duplicate Customer IDs:",
      customers["customer_id"].duplicated().sum())

print("Duplicate Product IDs:",
      products["product_id"].duplicated().sum())

print("Duplicate Order IDs:",
      orders["order_id"].duplicated().sum())

print("Duplicate Return IDs:",
      returns["return_id"].duplicated().sum())

print("\n" + "=" * 60)
print("FOREIGN KEY VALIDATION")
print("=" * 60)

print("Orders with invalid Customer IDs:",
      (~orders["customer_id"].isin(
          customers["customer_id"])).sum())

print("Order items with invalid Order IDs:",
      (~order_items["order_id"].isin(
          orders["order_id"])).sum())

print("Order items with invalid Product IDs:",
      (~order_items["product_id"].isin(
          products["product_id"])).sum())

print("Returns with invalid Order IDs:",
      (~returns["order_id"].isin(
          orders["order_id"])).sum())

print("Returns with invalid Product IDs:",
      (~returns["product_id"].isin(
          products["product_id"])).sum())

print("Orders without order items:",
      (~orders["order_id"].isin(
          order_items["order_id"])).sum())
# ==========================================
# DATE CONSISTENCY VALIDATION
# ==========================================

print("\n" + "=" * 60)
print("DATE CONSISTENCY VALIDATION")
print("=" * 60)

customers["signup_date"] = pd.to_datetime(
    customers["signup_date"], errors="coerce")

orders["order_date"] = pd.to_datetime(
    orders["order_date"], errors="coerce")

returns["return_date"] = pd.to_datetime(
    returns["return_date"], errors="coerce")

print("Invalid signup dates:",
      customers["signup_date"].isna().sum())

print("Invalid order dates:",
      orders["order_date"].isna().sum())

print("Invalid return dates:",
      returns["return_date"].isna().sum())

# Check orders before customer signup
customer_orders = orders.merge(
    customers[["customer_id", "signup_date"]],
    on="customer_id",
    how="left"
)

print("Orders before signup:",
      (customer_orders["order_date"] <
       customer_orders["signup_date"]).sum())

# Check returns before orders
return_orders = returns.merge(
    orders[["order_id", "order_date"]],
    on="order_id",
    how="left"
)

print("Returns before order date:",
      (return_orders["return_date"] <
       return_orders["order_date"]).sum())


# ==========================================
# FINANCIAL VALIDATION
# ==========================================

print("\n" + "=" * 60)
print("FINANCIAL VALIDATION")
print("=" * 60)

order_totals = order_items.groupby("order_id").agg(
    calculated_revenue=("net_sales_inr", "sum"),
    calculated_cost=("cost_of_goods_inr", "sum"),
    calculated_quantity=("quantity", "sum")
).reset_index()

validation = orders.merge(
    order_totals,
    on="order_id",
    how="left"
)

print("Revenue mismatches:",
      (validation["order_revenue_inr"].round(2) !=
       validation["calculated_revenue"].round(2)).sum())

print("Cost mismatches:",
      (validation["order_cost_inr"].round(2) !=
       validation["calculated_cost"].round(2)).sum())

print("Quantity mismatches:",
      (validation["total_items"] !=
       validation["calculated_quantity"]).sum())