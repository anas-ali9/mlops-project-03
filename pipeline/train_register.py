import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

def load_and_preprocess():
    data = load_iris()
    return train_test_split(data.data, data.target, test_size=0.2, random_state=42)

def train_and_evaluate(X_train, X_test, y_train, y_test):
    mlflow.set_experiment("iris-mlops-pipeline")
    with mlflow.start_run() as run:
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        mlflow.log_metric("accuracy", acc)
        mlflow.sklearn.log_model(
            sk_model=model,
            artifact_path="model",
            registered_model_name="iris-classifier",
            skops_trusted_types=["sklearn.tree._tree.Tree"]
        )
        print(f"Run ID: {run.info.run_id} | Accuracy: {acc:.4f}")

if __name__ == "__main__":
    X_train, X_test, y_train, y_test = load_and_preprocess()
    train_and_evaluate(X_train, X_test, y_train, y_test)
