from src.data_preprocessing import load_data, get_train_test
from src.model_training import train_model, save_model
from src.evaluation import evaluate_model
import os


def main():
    root = os.path.dirname(__file__)
    data_path = os.path.join(root, "data", "student_data.csv")

    df = load_data(data_path)
    X_train, X_test, y_train, y_test = get_train_test(df)

    model = train_model(X_train, y_train)
    model_path = os.path.join(root, "models", "linear_regression.joblib")
    save_model(model, model_path)

    metrics = evaluate_model(model, X_test, y_test)
    print("Training complete.")
    print(f"Saved model to: {model_path}")
    print("Evaluation metrics:")
    for k, v in metrics.items():
        print(f" - {k}: {v:.3f}")


if __name__ == "__main__":
    main()
