"""Basic tests for the end-to-end ML workflow helpers."""
import tempfile
import unittest
from pathlib import Path

import numpy as np

from ml_workflow import build_pipeline, load_dataset, load_pipeline, save_pipeline, split_dataset


class MLWorkflowTests(unittest.TestCase):
    def test_dataset_has_matching_feature_and_target_rows(self):
        X, y, feature_names, class_names = load_dataset()
        self.assertEqual(X.shape[0], y.shape[0])
        self.assertEqual(X.shape[1], len(feature_names))
        self.assertGreaterEqual(len(class_names), 2)

    def test_split_preserves_all_samples(self):
        X, y, _feature_names, _class_names = load_dataset()
        X_train, X_test, y_train, y_test = split_dataset(X, y)
        self.assertEqual(len(X_train) + len(X_test), len(X))
        self.assertEqual(len(y_train) + len(y_test), len(y))

    def test_pipeline_can_fit_and_predict(self):
        X, y, _feature_names, _class_names = load_dataset()
        X_train, X_test, y_train, _y_test = split_dataset(X, y)
        model = build_pipeline().fit(X_train, y_train)
        predictions = model.predict(X_test[:3])
        self.assertEqual(predictions.shape, (3,))
        self.assertTrue(np.issubdtype(predictions.dtype, np.integer))

    def test_pipeline_can_be_saved_and_loaded(self):
        X, y, _feature_names, _class_names = load_dataset()
        model = build_pipeline().fit(X, y)
        with tempfile.TemporaryDirectory() as temp_dir:
            model_path = Path(temp_dir) / "nested" / "model.joblib"
            save_pipeline(model, model_path)
            loaded_model = load_pipeline(model_path)
            self.assertEqual(model.predict(X[:2]).tolist(), loaded_model.predict(X[:2]).tolist())


if __name__ == "__main__":
    unittest.main()
