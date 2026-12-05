"""Explore relationships and distributions with scatter and histogram charts."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

OUTPUT_DIR = Path(__file__).with_name("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

rng = np.random.default_rng(42)
study_hours = np.array([1, 2, 2.5, 3, 4, 4.5, 5, 6, 7, 8])
exam_scores = 48 + study_hours * 6 + rng.normal(0, 4, len(study_hours))
practice_scores = rng.normal(loc=75, scale=10, size=250)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].scatter(study_hours, exam_scores, alpha=0.8)
axes[0].set(title="Study Time and Exam Score", xlabel="Study hours", ylabel="Exam score")
axes[0].grid(True, alpha=0.3)

axes[1].hist(practice_scores, bins=15, edgecolor="black")
axes[1].set(title="Practice Score Distribution", xlabel="Score", ylabel="Frequency")

fig.tight_layout()
fig.savefig(OUTPUT_DIR / "scatter_and_histograms.png", dpi=150)
plt.show()
