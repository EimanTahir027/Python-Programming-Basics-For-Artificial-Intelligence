"""Summarize tabular data with groupby and aggregation."""
import pandas as pd

orders = pd.DataFrame(
    {
        "region": ["North", "South", "North", "East", "South", "East"],
        "product": ["Pen", "Book", "Book", "Pen", "Pen", "Book"],
        "quantity": [10, 4, 3, 8, 6, 5],
        "unit_price": [1.5, 7.0, 7.0, 1.5, 1.5, 7.0],
    }
)
orders["revenue"] = orders["quantity"] * orders["unit_price"]

print("Orders with calculated revenue:")
print(orders)

print("\nRevenue by region:")
print(orders.groupby("region", as_index=False)["revenue"].sum())

print("\nQuantity and average revenue by product:")
summary = orders.groupby("product").agg(
    total_quantity=("quantity", "sum"),
    average_revenue=("revenue", "mean"),
)
print(summary)
