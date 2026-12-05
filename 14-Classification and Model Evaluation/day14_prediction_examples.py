"""Make predictions for held-out Iris examples."""
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.25, random_state=42, stratify=iris.target
)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)

for features, actual, predicted in zip(X_test[:5], y_test[:5], model.predict(X_test[:5])):
    print("Features:", features)
    print("Actual:", iris.target_names[actual])
    print("Predicted:", iris.target_names[predicted])
    print("---")
