import pandas as pd
from sklearn.model_selection import train_test_split


def load_data(path: str) -> pd.DataFrame:
    """Load student CSV into a DataFrame."""
    return pd.read_csv(path)


def split_features_targets(df: pd.DataFrame):
    X = df[["attendance", "study_hours", "motivation", "previous_grade"]]
    y = df["final_grade"]
    return X, y


def get_train_test(df: pd.DataFrame, test_size=0.25, random_state=42):
    X, y = split_features_targets(df)
    return train_test_split(X, y, test_size=test_size, random_state=random_state)
