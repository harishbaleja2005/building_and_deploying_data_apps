from pathlib import Path
import joblib
import pandas as pd

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "gym_churn_model.joblib"
FEATURES = ["age", "visits_per_week", "months_active", "monthly_fee_inr"]


def main():
    model = joblib.load(MODEL_PATH)

    high_risk = pd.DataFrame([[25, 0, 1, 1200]], columns=FEATURES)
    low_risk = pd.DataFrame([[25, 6, 24, 1200]], columns=FEATURES)

    p_high = float(model.predict_proba(high_risk)[0][1])
    p_low = float(model.predict_proba(low_risk)[0][1])

    print(f"High-risk (0 visits, 1 month)  : {p_high:.4f} (expected > 0.60)")
    print(f"Low-risk  (6 visits, 24 months): {p_low:.4f} (expected < 0.20)")

    assert p_high > 0.60, f"Expected > 0.60, got {p_high:.4f}"
    assert p_low < 0.20, f"Expected < 0.20, got {p_low:.4f}"
    print("All assertions passed.")


if __name__ == "__main__":
    main()
