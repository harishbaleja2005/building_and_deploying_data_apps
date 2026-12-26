from pathlib import Path
import joblib
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Gym Churn Risk Predictor", page_icon="🏋️", layout="wide")

BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "gym_members.csv"
MODEL_PATH = BASE_DIR / "gym_churn_model.joblib"
FEATURES = ["age", "visits_per_week", "months_active", "monthly_fee_inr"]


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_data():
    return pd.read_csv(CSV_PATH)


model = load_model()
df = load_data()

with st.sidebar:
    st.header("Member Profile")
    age = st.number_input("Age", min_value=18, max_value=60, value=28, step=1)
    visits_per_week = st.slider("Visits per week", min_value=0, max_value=7, value=3)
    months_active = st.slider("Months active", min_value=1, max_value=36, value=6)
    monthly_fee_inr = st.selectbox("Monthly fee (INR)", [800, 1200, 1800], index=1)

st.title("Gym Member Churn Predictor")

tab_check, tab_overview = st.tabs(["Check a member", "Gym overview"])

with tab_check:
    input_df = pd.DataFrame(
        [[int(age), int(visits_per_week), int(months_active), int(monthly_fee_inr)]],
        columns=FEATURES,
    )
    churn_prob = float(model.predict_proba(input_df)[0][1])
    churn_pct = churn_prob * 100.0

    st.metric("Churn Risk", f"{churn_pct:.1f}%")
    if churn_pct < 30.0:
        st.success(f"Low churn risk ({churn_pct:.1f}%): member is likely to stay active.")
    else:
        st.error(f"Elevated churn risk ({churn_pct:.1f}%): consider a retention check-in.")

with tab_overview:
    col1, col2 = st.columns(2)

    with col1:
        fee_churn = (
            df.groupby("monthly_fee_inr", as_index=False)["churned"]
            .mean()
            .assign(churn_rate_pct=lambda d: d["churned"] * 100.0)
        )
        fee_churn["monthly_fee_inr"] = fee_churn["monthly_fee_inr"].astype(str)
        fig_bar = px.bar(
            fee_churn,
            x="monthly_fee_inr",
            y="churn_rate_pct",
            title="Churn Rate by Monthly Fee (INR)",
            labels={
                "monthly_fee_inr": "Monthly Fee (INR)",
                "churn_rate_pct": "Churn Rate (%)",
            },
            color="monthly_fee_inr",
        )
        fig_bar.update_layout(showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)

    with col2:
        hist_df = df.copy()
        hist_df["status"] = hist_df["churned"].map({0: "Retained (0)", 1: "Churned (1)"})
        fig_hist = px.histogram(
            hist_df,
            x="visits_per_week",
            color="status",
            barmode="group",
            title="Visits per Week Distribution by Churn Status",
            labels={
                "visits_per_week": "Visits per Week",
                "count": "Member Count",
                "status": "Status",
            },
        )
        st.plotly_chart(fig_hist, use_container_width=True)
