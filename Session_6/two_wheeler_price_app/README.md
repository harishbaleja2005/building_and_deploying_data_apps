# two_wheeler_price_app

Streamlit app to estimate used two-wheeler resale prices using a `RandomForestRegressor` trained on 1,000 synthetic listings, including a **10th–90th percentile likely price range** across all trees in `model.estimators_`.

## Live App
- **Streamlit Community Cloud URL:** `https://<your-app-name>.streamlit.app` *(replace with your deployed URL after connecting your GitHub repo on https://share.streamlit.io)*

## Setup in a Fresh Virtual Environment
```bash
python -m venv fresh_env
# On Windows (PowerShell):
fresh_env\Scripts\Activate.ps1
# On macOS / Linux:
source fresh_env/bin/activate

pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

## Files
- `requirements.txt` — Python dependencies (`streamlit`, `pandas`, `numpy`, `scikit-learn`, `joblib`)
- `.gitignore` — Excludes `fresh_env/`, `.venv/`, and Python cache files
- `train_model.py` — Generates synthetic data and trains `two_wheeler_model.pkl`
- `app.py` — Streamlit form with error handling and 10th–90th percentile range
- `deploy_error.png` — Screenshot of the missing `scikit-learn` log error from Manage app
- `live_update.png` — Screenshot of the updated live app showing the likely price range
