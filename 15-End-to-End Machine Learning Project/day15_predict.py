"""Load a previously saved pipeline and make a sample prediction."""
from pathlib import Path

from ml_workflow import load_dataset, load_pipeline

X, y, _feature_names, class_names = load_dataset()
model_path = Path(__file__).with_name("artifacts") / "wine_classifier.joblib"
model = load_pipeline(model_path)

sample = X[0].reshape(1, -1)
predicted_class = int(model.predict(sample)[0])
actual_class = int(y[0])

print("Predicted class:", class_names[predicted_class])
print("Actual class:   ", class_names[actual_class])
