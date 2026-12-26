import os
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Society Power Dashboard", page_icon="⚡", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "society_power.csv")

BLOCK_COLORS = {
    "A": "#2563eb",  # Blue
    "B": "#16a34a",  # Green
    "C": "#ea580c",  # Orange
    "D": "#9333ea",  # Purple
}

LABELS = {
    "month": "Month",
    "block": "Block",
    "units_kwh": "Electricity Usage (kWh)",
    "bill_inr": "Electricity Bill (INR)",
}


@st.cache_data
def load_power_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["month"] = pd.to_datetime(df["month"])
    return df


st.title("⚡ Residential Society Electricity Dashboard (2024–2025)")
st.write("24-month electricity consumption and billing analysis across Blocks A–D.")

df = load_power_data(CSV_PATH)

# Controls for Plotly interactive line chart (Task 1)
c1, c2 = st.columns(2)
with c1:
    metric = st.selectbox("Select Metric", ["units_kwh", "bill_inr"])
with c2:
    selected_block = st.radio("Show Block(s)", ["All", "A", "B", "C", "D"], horizontal=True)

plot_df = df if selected_block == "All" else df.loc[df["block"] == selected_block]

# Task 1 & 2: Plotly Express line chart with fixed colors, title, labels, and hover info
st.subheader("Monthly Trend by Block (Interactive Plotly)")
fig_line = px.line(
    plot_df,
    x="month",
    y=metric,
    color="block",
    title=f"Monthly {LABELS[metric]} — {selected_block if selected_block != 'All' else 'All Blocks'}",
    labels=LABELS,
    color_discrete_map=BLOCK_COLORS,
    hover_data={"month": "|%b %Y", "block": True, metric: ":,.2f"},
)
fig_line.update_layout(hovermode="x unified", legend_title_text="Block")
st.plotly_chart(fig_line, use_container_width=True)

st.divider()

# Task 2: Plotly Express bar chart sorted from highest to lowest total units
left_col, right_col = st.columns(2)
with left_col:
    st.subheader("Total Units per Block (Sorted, Plotly)")
    block_totals = (
        df.groupby("block", as_index=False)["units_kwh"]
        .sum()
        .sort_values(by="units_kwh", ascending=False)
    )
    fig_bar = px.bar(
        block_totals,
        x="block",
        y="units_kwh",
        color="block",
        title="Total Electricity Usage per Block (24 Months)",
        labels=LABELS,
        color_discrete_map=BLOCK_COLORS,
        category_orders={"block": block_totals["block"].tolist()},
    )
    fig_bar.update_layout(showlegend=False)
    st.plotly_chart(fig_bar, use_container_width=True)

# Task 4: Native Streamlit area chart of society-wide monthly units
with right_col:
    st.subheader("Society-Wide Units per Month (Native Area Chart)")
    monthly_total = df.groupby("month")["units_kwh"].sum()
    st.area_chart(monthly_total)

st.divider()

# Expandable view showing Task 3 & 4 native Streamlit line_chart and bar_chart
with st.expander("View Native Streamlit Charts (`st.line_chart` pivot & `st.bar_chart`)"):
    st.subheader("Native `st.line_chart` (Pivoted by Block)")
    pivot_df = df.pivot(index="month", columns="block", values="units_kwh")
    st.line_chart(pivot_df)

    st.subheader("Native `st.bar_chart` (Total Units per Block)")
    st.bar_chart(df.groupby("block")["units_kwh"].sum())
