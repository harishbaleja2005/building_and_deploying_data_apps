import os
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "coaching_marks.csv")
WRONG_CSV_PATH = os.path.join(BASE_DIR, "wrong_file.csv")


def generate_coaching_data(n_rows: int = 150):
    np.random.seed(42)

    student_ids = [f"S{i:03d}" for i in range(1, n_rows + 1)]
    batches = np.random.choice(["Morning", "Evening", "Weekend"], size=n_rows)
    subjects = np.random.choice(["Maths", "Science", "English"], size=n_rows)
    marks = np.random.normal(loc=62, scale=15, size=n_rows).clip(0, 100).round().astype(int)
    attendance_pct = np.random.randint(50, 101, size=n_rows)
    fees_paid = np.random.choice(["Yes", "No"], size=n_rows, p=[0.80, 0.20])

    df = pd.DataFrame({
        "student_id": student_ids,
        "batch": batches,
        "subject": subjects,
        "marks": marks,
        "attendance_pct": attendance_pct,
        "fees_paid": fees_paid,
    })
    df.to_csv(CSV_PATH, index=False)

    # 5-row wrong file for schema-validation testing
    wrong_df = pd.DataFrame({
        "a": [1, 2, 3, 4, 5],
        "b": ["x", "y", "z", "w", "v"],
    })
    wrong_df.to_csv(WRONG_CSV_PATH, index=False)

    print(f"Saved '{CSV_PATH}' ({len(df)} rows, {len(df.columns)} columns).")
    print(f"Saved '{WRONG_CSV_PATH}' ({len(wrong_df)} rows, cols={list(wrong_df.columns)}).")
    return df, wrong_df


if __name__ == "__main__":
    df, _ = generate_coaching_data()
    print("\nSummary statistics:")
    print(df[["marks", "attendance_pct"]].describe().round(2).to_string())
    print("\nfees_paid distribution:")
    print(df["fees_paid"].value_counts(normalize=True).round(3).to_string())
