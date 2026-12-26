import os
import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "two_wheeler_model.pkl")

FEATURE_COLUMNS = ["age_years", "km_driven", "engine_cc", "owners"]


def generate_and_train():
    np.random.seed(42)
    n_samples = 1000

    # np.random.randint excludes the upper bound
    age_years = np.random.randint(1, 13, size=n_samples)          # 1 to 12
    km_driven = np.random.randint(2000, 90001, size=n_samples)    # 2,000 to 90,000
    engine_cc = np.random.choice([100, 110, 125, 150, 200, 350], size=n_samples)
    owners = np.random.randint(1, 4, size=n_samples)              # 1 to 3
    noise = np.random.normal(loc=0, scale=4000, size=n_samples)

    price_inr = (
        90000
        + 280 * engine_cc
        - 4500 * age_years
        - 0.35 * km_driven
        - 3000 * (owners - 1)
        + noise
    )

    df = pd.DataFrame({
        "age_years": age_years,
        "km_driven": km_driven,
        "engine_cc": engine_cc,
        "owners": owners,
        "price_inr": price_inr,
    })

    X = df[FEATURE_COLUMNS]
    y = df["price_inr"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Dataset shape : {df.shape}")
    print(f"Test MAE      : Rs {mae:,.2f}")
    print(f"Test R2       : {r2:.4f}")
    assert r2 >= 0.90, f"Expected R2 >= 0.90, got {r2:.4f}"

    joblib.dump(model, MODEL_PATH)
    print(f"Saved model to '{MODEL_PATH}'.")

    # Task 4 sanity checks
    sample_1 = pd.DataFrame([[3, 15000, 150, 1]], columns=FEATURE_COLUMNS)
    sample_2 = pd.DataFrame([[8, 60000, 125, 2]], columns=FEATURE_COLUMNS)
    p1 = int(round(model.predict(sample_1)[0] / 100.0) * 100)
    p2 = int(round(model.predict(sample_2)[0] / 100.0) * 100)
    print(f"Check 1 (3y, 15k km, 150cc, 1 owner) : Rs {p1:,}")
    print(f"Check 2 (8y, 60k km, 125cc, 2 owners): Rs {p2:,}")
    assert 100000 <= p1 <= 125000, f"Check 1 out of range: {p1}"
    assert 55000 <= p2 <= 75000, f"Check 2 out of range: {p2}"
    print("Both prediction range checks passed!")


if __name__ == "__main__":
    generate_and_train()
