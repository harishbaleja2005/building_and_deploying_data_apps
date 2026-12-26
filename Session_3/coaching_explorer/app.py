import streamlit as st
import pandas as pd

st.set_page_config(page_title="Ahmedabad Coaching Explorer", page_icon="📊", layout="wide")

REQUIRED_COLUMNS = ["batch", "attendance_pct", "fees_paid"]

st.title("Apex Horizon Coaching — Student Marks Explorer")
st.write("Upload a student marks CSV file to preview, validate, and filter records.")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # Task 2: Safe schema validation
    missing_cols = sorted(set(REQUIRED_COLUMNS) - set(df.columns))
    if missing_cols:
        st.error(f"Missing required column(s): {', '.join(missing_cols)}. Please upload a valid coaching marks CSV.")
        st.stop()

    # Task 4: Preview rows with st.number_input + row/column counts
    st.subheader("Data Preview")
    n_rows = st.number_input("Rows to preview", min_value=5, max_value=50, value=10, step=1)
    st.write(f"Rows: **{df.shape[0]}** | Columns: **{df.shape[1]}**")
    st.dataframe(df.head(int(n_rows)), use_container_width=True)

    st.divider()

    # Task 1: Basic filtering using boolean masks and .loc (NOT query())
    st.subheader("Filter Students")
    c1, c2, c3 = st.columns(3)
    with c1:
        selected_batch = st.selectbox("Batch", ["All", "Morning", "Evening", "Weekend"])
    with c2:
        min_attendance = st.slider("Minimum attendance_pct", min_value=50, max_value=100, value=50)
    with c3:
        selected_fees = st.radio("Fees Paid", ["All", "Yes", "No"], horizontal=True)

    mask = df["attendance_pct"] >= min_attendance
    if selected_batch != "All":
        mask = mask & (df["batch"] == selected_batch)
    if selected_fees != "All":
        mask = mask & (df["fees_paid"] == selected_fees)

    filtered_df = df.loc[mask]

    st.write(f"Showing {len(filtered_df)} of {len(df)} students")
    st.dataframe(filtered_df, use_container_width=True)
else:
    st.info("Please upload a CSV file above to explore student marks and attendance.")
