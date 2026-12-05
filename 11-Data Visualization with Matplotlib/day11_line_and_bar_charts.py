"""Create a line chart and a bar chart with Matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt

OUTPUT_DIR = Path(__file__).with_name("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

months = ["Jan", "Feb", "Mar", "Apr", "May"]
monthly_visitors = [120, 150, 138, 190, 215]
products = ["Books", "Pens", "Bags"]
units_sold = [45, 80, 30]

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(months, monthly_visitors, marker="o", label="Visitors")
axes[0].set(title="Monthly Visitors", xlabel="Month", ylabel="Visitors")
axes[0].grid(True, alpha=0.3)
axes[0].legend()

axes[1].bar(products, units_sold)
axes[1].set(title="Units Sold by Product", xlabel="Product", ylabel="Units")

fig.tight_layout()
fig.savefig(OUTPUT_DIR / "line_and_bar_charts.png", dpi=150)
plt.show()
