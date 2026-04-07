# UB Farm Stand Forecasting & Decision Support System

A deployable pilot analytics application for forecasting weekly student attendance at the UB Farm Stand and translating forecasts into staffing and supply planning recommendations.

## Features
- Weekly attendance forecasting
- Demand-aware staffing recommendations
- Supply planning recommendations
- Streamlit dashboard
- Scenario-ready structure for future expansion

## Repo Structure
- `data/raw/` raw input CSV files
- `data/processed/` processed feature tables
- `artifacts/models/` saved trained models
- `artifacts/forecasts/` generated forecast outputs
- `src/` core application logic
- `dashboard/` Streamlit app
- `scripts/` runnable pipeline entrypoints

## Run Locally
```bash
pip install -r requirements.txt
python scripts/run_pipeline.py
streamlit run dashboard/app.py
```
