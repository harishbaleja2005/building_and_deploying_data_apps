# coaching_explorer

Streamlit CSV explorer for **Apex Horizon Coaching** (Ahmedabad) student marks and attendance.

## Generate Data & Run
```bash
pip install streamlit pandas numpy
python coaching_explorer/make_coaching_data.py
streamlit run coaching_explorer/app.py
```

## Files
- `make_coaching_data.py` — Generates `coaching_marks.csv` (150 rows, `np.random.seed(42)`) and 5-row `wrong_file.csv`
- `app.py` — Streamlit explorer with CSV upload, preview, schema validation, and boolean-mask `.loc` filtering
- `good_upload.png` — Screenshot with `coaching_marks.csv` uploaded and filtered
- `wrong_upload.png` — Screenshot with `wrong_file.csv` showing safe missing-column error
