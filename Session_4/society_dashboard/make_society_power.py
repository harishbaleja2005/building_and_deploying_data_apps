import os
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "society_power.csv")


def generate_society_power():
    np.random.seed(42)

    months = pd.date_range(start="2024-01-01", periods=24, freq="MS")
    blocks = ["A", "B", "C", "D"]
    block_bases = {
        "A": 1800,
        "B": 2100,
        "C": 2350,
        "D": 2600,
    }

    rows = []
    for m in months:
        summer_bump = 300 if m.month in (4, 5, 6) else 0
        for b in blocks:
            noise = np.random.normal(loc=0, scale=80)
            units_kwh = round(float(block_bases[b] + summer_bump + noise), 2)
            bill_inr = round(float(units_kwh * 7.5), 2)
            rows.append({
                "month": m.strftime("%Y-%m-%d"),
                "block": b,
                "units_kwh": units_kwh,
                "bill_inr": bill_inr,
            })

    df = pd.DataFrame(rows)
    df.to_csv(CSV_PATH, index=False)
    print(f"Saved '{CSV_PATH}' ({len(df)} rows, {len(df.columns)} columns).")
    return df


if __name__ == "__main__":
    df = generate_society_power()
    print("\nTotal units_kwh per block (sorted high to low):")
    print(df.groupby("block")["units_kwh"].sum().sort_values(ascending=False).round(2).to_string())
    print("\nSummary statistics:")
    print(df[["units_kwh", "bill_inr"]].describe().round(2).to_string())
