# society_dashboard

Streamlit + Plotly dashboard visualizing 24 months of electricity usage (`units_kwh`) and billing (`bill_inr`) across Blocks A–D.

## Install & Run
```bash
pip install streamlit pandas numpy plotly
python society_dashboard/make_society_power.py
streamlit run society_dashboard/app.py
```

## Files
- `make_society_power.py` — Generates `society_power.csv` (96 rows, `np.random.seed(42)`)
- `society_power.csv` — 24-month dataset for Blocks A–D (`2024-01-01` to `2025-12-01`)
- `app.py` — Interactive Streamlit + Plotly Express dashboard with `@st.cache_data`
- `final_dashboard.png` — Dashboard output screenshot
