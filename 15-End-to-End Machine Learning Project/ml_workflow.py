"""Reusable helpers for the end-to-end Wine classification example."""
from pathlib import Path
from typing import Any, List, Tuple

import joblib
from sklearn.datasets import load_wine
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def load_dataset() -> Tuple[Any, Any, List[str], List[str]]:
    """Return features, target, feature names, and class names."""
    dataset = load_wine()
    return dataset.data, dataset.target, list(dataset.feature_names), list(dataset.target_names)


def build_pipeline() -> Pipeline:
    """Create preprocessing and classification steps in one pipeline."""
    return Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=2000, random_state=42)),
        ]
    )


def split_dataset(X: Any, y: Any, test_size: float = 0.25, random_state: int = 42):
    """Create stratified train/test subsets."""
    return train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )


def save_pipeline(model: Pipeline, destination: Path) -> Path:
    """Save a fitted pipeline to a local file."""
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, destination)
    return destination


def load_pipeline(source: Path) -> Pipeline:
    """Load a pipeline from a trusted local file."""
    source = Path(source)
    if not source.is_file():
        raise FileNotFoundError(
            f"Model file not found: {source}. Run day15_train_evaluate.py first."
        )
    return joblib.load(source)
