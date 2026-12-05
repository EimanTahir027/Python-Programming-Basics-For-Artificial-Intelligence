"""Save a simple figure to disk without requiring a chart window."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Useful for headless environments and automated runs.
import matplotlib.pyplot as plt

OUTPUT_DIR = Path(__file__).with_name("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

categories = ["A", "B", "C", "D"]
values = [12, 19, 14, 23]

fig, axis = plt.subplots(figsize=(7, 4))
axis.bar(categories, values)
axis.set_title("Example Category Comparison")
axis.set_xlabel("Category")
axis.set_ylabel("Value")
fig.tight_layout()
output_path = OUTPUT_DIR / "category_comparison.png"
fig.savefig(output_path, dpi=150, bbox_inches="tight")
plt.close(fig)
print(f"Chart saved to: {output_path}")
