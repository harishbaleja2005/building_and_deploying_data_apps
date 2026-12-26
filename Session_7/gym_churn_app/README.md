# gym_churn_app

Streamlit app predicting gym member churn risk with `LogisticRegression` and Plotly overview charts.

## Live App
- **Streamlit Community Cloud:** `https://<your-app-name>.streamlit.app` *(replace with your live URL after deploying)*

## Local Setup & Run
```bash
pip install -r requirements.txt
python train_gym_model.py
python run_tests.py
streamlit run app.py
```

## Files
- `train_gym_model.py` — Generates `gym_members.csv` (600 rows, `np.random.seed(42)`) and trains `gym_churn_model.joblib`
- `app.py` — Wide-layout Streamlit app with sidebar inputs and two tabs (`Check a member`, `Gym overview`)
- `run_tests.py` — Probability sanity checks for high-risk and low-risk member profiles
- `requirements.txt` — Python dependencies
