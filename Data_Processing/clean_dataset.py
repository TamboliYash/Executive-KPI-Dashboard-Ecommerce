"""Prepare Power BI inputs from the seven synthetic CSVs. Run with Python and pandas."""
from pathlib import Path
import shutil
import pandas as pd

root = Path(__file__).resolve().parents[1]
source = root / "Dataset"
out = root / "Cleaned_Dataset"
docs = root / "Documentation"
names = ["customers", "products", "orders", "order_items", "returns",
         "website_traffic_daily", "marketing_spend_daily"]
tables = {n: pd.read_csv(source / (n + ".csv")) for n in names}
c, p, o, items, r, traffic, spend = tables.values()
checks = {}

def check(label, failures):
    checks[label] = int(failures)
    if failures:
        raise ValueError(f"{label}: {failures}. Review the source files before continuing.")

for name, df in tables.items():
    check(name + " missing values", df.isna().sum().sum())
    check(name + " duplicate rows", df.duplicated().sum())
    for col in df.columns:
        if col.endswith("date"):
            df[col] = pd.to_datetime(df[col], format="%Y-%m-%d", errors="raise")

for df, key in [(c,"customer_id"), (o,"order_id"), (p,"product_id"), (r,"return_id")]:
    check("Repeated " + key, df[key].duplicated().sum())
check("Unknown order customers", (~o.customer_id.isin(c.customer_id)).sum())
check("Unknown item products", (~items.product_id.isin(p.product_id)).sum())
check("Unknown item orders", (~items.order_id.isin(o.order_id)).sum())
check("Orders without items", (~o.order_id.isin(items.order_id)).sum())
pair = ["order_id", "product_id"]
check("Returns without matching order and product",
      (~pd.MultiIndex.from_frame(r[pair]).isin(pd.MultiIndex.from_frame(items[pair]))).sum())
by_order = o.set_index("order_id")
check("Returns before order", (r.return_date < r.order_id.map(by_order.order_date)).sum())
check("Returns on orders without delivered status",
      (r.order_id.map(by_order.order_status) != "Delivered").sum())
for field, line in [("order_revenue_inr","net_sales_inr"), ("order_cost_inr","cost_of_goods_inr"),
                    ("total_items","quantity")]:
    expected = items.groupby("order_id")[line].sum().reindex(by_order.index)
    check(field + " mismatches", (expected.round(2) != by_order[field].round(2)).sum())

keys = ["date", "channel"]
for name, frame in [("traffic", traffic), ("spend", spend)]:
    check(name + " duplicate date/channel pairs", frame.duplicated(keys).sum())
actual = o.rename(columns={"order_date":"date"}).groupby(keys).size()
reported = traffic.set_index(keys).orders
check("Traffic order count differences", reported.sub(actual, fill_value=0).ne(0).sum())

# Synthetic assumption: registration is required by the first order, including same-day signup.
def early_orders(customers):
    signup = customers.set_index("customer_id").signup_date
    return int((o.order_date < o.customer_id.map(signup)).sum())

before = early_orders(c)
first = c.customer_id.map(o.groupby("customer_id").order_date.min())
changed = first < c.signup_date
audit = c.loc[changed, ["customer_id", "signup_date"]].rename(
    columns={"signup_date": "original_signup_date"})
audit["adjusted_signup_date"] = first[changed]
clean = c.copy()
clean.loc[changed, "signup_date"] = first[changed]
check("Orders before adjusted signup", early_orders(clean))

out.mkdir(exist_ok=True)
docs.mkdir(exist_ok=True)
clean.to_csv(out / "customers.csv", index=False, date_format="%Y-%m-%d")
for name in names[1:]:
    filename = name + ".csv"
    shutil.copyfile(source / filename, out / filename)
    if (source / filename).read_bytes() != (out / filename).read_bytes():
        raise IOError(filename)
saved = pd.read_csv(out / "customers.csv", parse_dates=["signup_date"])
pd.testing.assert_frame_equal(saved, clean, check_dtype=False)
after = early_orders(saved)
check("Orders before signup after reloading CSV", after)
audit.to_csv(docs / "Signup_Date_Adjustments.csv", index=False, date_format="%Y-%m-%d")
report = f"""# Day 2 | E-commerce data quality

Synthetic data for dashboard practice. All {len(o):,} orders and {len(c):,} customer records were retained.

## Signup dates

{before:,} orders preceded the recorded signup date of {len(audit):,} customers. The synthetic
generator sampled these dates independently. Assuming registration by the first order,
we used each affected customer's earliest order date as a proxy for signup.
The saved files contain {after} orders before signup. Only the customer CSV changed.

See [adjustment log](Signup_Date_Adjustments.csv) for both dates.
Avoid interpreting adjusted dates as observed acquisition dates or using them to measure
time to first purchase. Reassess this rule for businesses that allow guest checkout.

## Coverage

Orders span {o.order_date.min():%d %b %Y} to {o.order_date.max():%d %b %Y}.
{(r.return_date > o.order_date.max()).sum()} returns occurred after the last order date.
Extend the Power BI calendar through {r.return_date.max():%d %b %Y} for refund reporting.

| Table | Rows |
|---|---:|
""" + "".join(f"| {n} | {len(df):,} |\n" for n,df in tables.items())
report += "\n## Validation results\n\n| Check | Exceptions |\n|---|---:|\n"
report += "".join(f"| {label} | {count} |\n" for label,count in checks.items())
report += "\nRun `py Data_Processing/clean_dataset.py` from the project root with pandas installed. Each run rebuilds the outputs from Dataset. Load only Cleaned_Dataset into Power BI.\n"
(docs / "Data_Quality_Report.md").write_text(report, encoding="utf-8")
print("Orders before signup (original):", before)
print("Customer dates adjusted:", len(audit))
print("Orders before signup (cleaned):", after)
print("Verified seven CSVs in", out)
