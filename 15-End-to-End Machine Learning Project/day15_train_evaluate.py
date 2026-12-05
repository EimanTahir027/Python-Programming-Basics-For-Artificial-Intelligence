"""Train, evaluate, and save an end-to-end classification pipeline."""
from pathlib import Path

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from ml_workflow import build_pipeline, load_dataset, save_pipeline, split_dataset

X, y, _feature_names, class_names = load_dataset()
X_train, X_test, y_train, y_test = split_dataset(X, y)

model = build_pipeline()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print(f"Accuracy: {accuracy_score(y_test, predictions):.3f}")
print("\nClassification report:")
print(classification_report(y_test, predictions, target_names=class_names))
print("Confusion matrix:")
print(confusion_matrix(y_test, predictions))

model_path = Path(__file__).with_name("artifacts") / "wine_classifier.joblib"
save_pipeline(model, model_path)
print(f"\nSaved fitted pipeline to: {model_path}")
