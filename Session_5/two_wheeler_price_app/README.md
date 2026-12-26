# two_wheeler_price_app

Streamlit app to estimate used two-wheeler resale prices using a `RandomForestRegressor` trained on 1,000 synthetic listings.

## Install & Train
```bash
pip install streamlit pandas numpy scikit-learn joblib
python two_wheeler_price_app/train_model.py
```

## Run App
```bash
streamlit run two_wheeler_price_app/app.py
```

## Test Missing-Model Error Handling
```bash
mv two_wheeler_price_app/two_wheeler_model.pkl two_wheeler_price_app/two_wheeler_model.pkl.bak
streamlit run two_wheeler_price_app/app.py
# Restore afterward:
mv two_wheeler_price_app/two_wheeler_model.pkl.bak two_wheeler_price_app/two_wheeler_model.pkl
```
