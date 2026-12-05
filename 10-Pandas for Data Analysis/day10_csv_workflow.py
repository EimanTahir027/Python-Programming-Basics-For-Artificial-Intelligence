"""Read a CSV file, calculate a summary, and export the result."""
from pathlib import Path
import pandas as pd

DATA_FILE = Path(__file__).with_name("sample_sales.csv")
OUTPUT_FILE = Path(__file__).with_name("sales_summary.csv")

sales = pd.read_csv(DATA_FILE, parse_dates=["date"])
sales["revenue"] = sales["quantity"] * sales["unit_price"]

print("Dataset preview:")
print(sales.head())
print("\nTotal revenue:", round(sales["revenue"].sum(), 2))

summary = (
    sales.groupby("region", as_index=False)
    .agg(total_quantity=("quantity", "sum"), total_revenue=("revenue", "sum"))
    .sort_values("total_revenue", ascending=False)
)
summary.to_csv(OUTPUT_FILE, index=False)

print(f"\nSummary saved to: {OUTPUT_FILE}")
print(summary)
