# CogniStrat – Cognitive Decision Intelligence Framework

Upload any dataset, get automated insights, predictive driver analysis, a what-if simulation workspace with
multi-objective ranking, a rule-based AI advisor and a decision tracker.

Designed and Developed by **Mohamed Riyaz S**

## Run locally (VS Code)
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows   (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
streamlit run app.py
```
Open http://localhost:8501. Use **Load sample** or upload CSV / TSV / XLSX / JSON / Parquet.
A ready sample is in `data/sample_business_data.csv`.

## Deploy on Streamlit Community Cloud
1. Push this folder to a GitHub repository.
2. Go to https://share.streamlit.io → **New app** → pick the repo, branch `main`, main file `app.py`.
3. Click **Deploy**. Dependencies install from `requirements.txt`.

## Structure
- `app.py` – UI (navbar, tabs, charts)
- `engine.py` – ingestion, profiling, ridge model, scenario scoring, advisor
- `.streamlit/config.toml` – theme and upload limit
- `data/` – sample data; decision log (`decision_log.json`) is created at runtime

Note: on Streamlit Cloud the decision log resets when the app restarts. Connect a database for permanent storage.
