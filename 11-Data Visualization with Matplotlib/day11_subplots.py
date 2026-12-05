"""Compare several chart types using Matplotlib subplots."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

OUTPUT_DIR = Path(__file__).with_name("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

x = np.arange(1, 8)
values = np.array([3, 5, 4, 7, 6, 8, 9])

fig, axes = plt.subplots(2, 2, figsize=(9, 7))
axes[0, 0].plot(x, values, marker="o")
axes[0, 0].set_title("Line chart")
axes[0, 1].bar(x, values)
axes[0, 1].set_title("Bar chart")
axes[1, 0].scatter(x, values * 1.5)
axes[1, 0].set_title("Scatter plot")
axes[1, 1].hist(values, bins=5, edgecolor="black")
axes[1, 1].set_title("Histogram")

for axis in axes.flat:
    axis.set_xlabel("Example values")
    axis.grid(True, alpha=0.2)

fig.suptitle("A Small Visualization Gallery")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "subplot_gallery.png", dpi=150)
plt.show()
