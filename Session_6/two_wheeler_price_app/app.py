import os
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Used Two-Wheeler Price Estimator", page_icon="🛵", layout="centered")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "two_wheeler_model.pkl")
FEATURE_COLUMNS = ["age_years", "km_driven", "engine_cc", "owners"]


def format_inr(amount: int) -> str:
    """Format integer amount in Indian numbering style, e.g., 109500 -> '1,09,500'."""
    s = str(int(abs(amount)))
    if len(s) <= 3:
        res = s
    else:
        last3 = s[-3:]
        rest = s[:-3]
        parts = []
        while len(rest) > 2:
            parts.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            parts.append(rest)
        res = ",".join(reversed(parts)) + "," + last3
    return f"-{res}" if amount < 0 else res


@st.cache_resource
def load_model(path: str):
    return joblib.load(path)


st.title("🛵 Used Two-Wheeler Price Estimator")
st.write("Enter the bike or scooter details below to estimate its resale price in INR.")

try:
    model = load_model(MODEL_PATH)
except FileNotFoundError:
    st.error(
        f"Model file not found at `{MODEL_PATH}`. "
        "Please run `python train_model.py` first to generate `two_wheeler_model.pkl`."
    )
    st.stop()

with st.form("price_estimator_form"):
    c1, c2 = st.columns(2)
    with c1:
        age_years = st.number_input("Age (years)", min_value=1, max_value=12, value=3, step=1)
        engine_cc = st.selectbox("Engine Capacity (cc)", [100, 110, 125, 150, 200, 350], index=3)
    with c2:
        km_driven = st.number_input("Kilometers Driven", min_value=0, max_value=90000, value=15000, step=500)
        owners = st.radio("Number of Owners", [1, 2, 3], horizontal=True)

    submitted = st.form_submit_button("Estimate price")

if submitted:
    if age_years > 5 and km_driven < 5000:
        st.error(
            "Invalid input: a two-wheeler older than 5 years with fewer than 5,000 km driven "
            "looks suspicious. Please verify the odometer reading and try again."
        )
    else:
        input_df = pd.DataFrame(
            [[int(age_years), int(km_driven), int(engine_cc), int(owners)]],
            columns=FEATURE_COLUMNS,
        )
        raw_pred = model.predict(input_df)[0]
        rounded_pred = int(round(raw_pred / 100.0) * 100)

        # Task 4: Per-tree predictions -> 10th and 90th percentile likely range
        X_np = input_df.to_numpy()
        tree_preds = np.array([tree.predict(X_np)[0] for tree in model.estimators_])
        low_p10 = int(round(np.percentile(tree_preds, 10) / 100.0) * 100)
        high_p90 = int(round(np.percentile(tree_preds, 90) / 100.0) * 100)

        st.success(f"Estimated price: Rs {format_inr(rounded_pred)}")
        st.info(
            f"Likely price range (10th–90th percentile across {len(model.estimators_)} trees): "
            f"**Rs {format_inr(low_p10)} – Rs {format_inr(high_p90)}**"
        )
