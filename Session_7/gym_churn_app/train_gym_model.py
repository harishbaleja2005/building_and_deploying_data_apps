from pathlib import Path
import numpy as np
import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix

BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "gym_members.csv"
MODEL_PATH = BASE_DIR / "gym_churn_model.joblib"
FEATURES = ["age", "visits_per_week", "months_active", "monthly_fee_inr"]


def generate_and_train():
    np.random.seed(42)
    n_rows = 600

    age = np.random.randint(18, 61, size=n_rows)
    visits_per_week = np.random.randint(0, 8, size=n_rows)
    months_active = np.random.randint(1, 37, size=n_rows)
    monthly_fee_inr = np.random.choice([800, 1200, 1800], size=n_rows)

    logit = 2.5 - 0.9 * visits_per_week - 0.04 * months_active
    churn_prob = 1.0 / (1.0 + np.exp(-logit))
    churned = (np.random.rand(n_rows) < churn_prob).astype(int)

    df = pd.DataFrame({
        "age": age,
        "visits_per_week": visits_per_week,
        "months_active": months_active,
        "monthly_fee_inr": monthly_fee_inr,
        "churned": churned,
    })
    df.to_csv(CSV_PATH, index=False)

    X = df[FEATURES]
    y = df["churned"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=42
    )

    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    prec = precision_score(y_test, y_pred, zero_division=0)
    rec = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)
    cm = confusion_matrix(y_test, y_pred)

    print(f"Saved '{CSV_PATH.name}' ({len(df)} rows, churn rate={y.mean():.2%}).")
    print(f"Precision : {prec:.4f}")
    print(f"Recall    : {rec:.4f}")
    print(f"F1 Score  : {f1:.4f}")
    print("Confusion Matrix:")
    print(cm)

    joblib.dump(model, MODEL_PATH)
    print(f"Saved model to '{MODEL_PATH.name}'.")


if __name__ == "__main__":
    generate_and_train()
