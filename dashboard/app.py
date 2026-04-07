import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.config import ATTENDANCE_PATH
from src.decisions.engine import recommend_staffing, recommend_supply

ROOT = Path(__file__).parent.parent
FORECAST_PATH = ROOT / "artifacts" / "forecasts" / "latest_forecast.json"

st.set_page_config(page_title="UB Farm Stand Forecast", layout="wide")
st.title("UB Farm Stand Forecast Dashboard")

if not FORECAST_PATH.exists():
    st.error("No forecast found. Run: python scripts/run_pipeline.py")
    st.stop()

with open(FORECAST_PATH) as f:
    forecast = json.load(f)

predicted = forecast["predicted"]
lower_ci = forecast["lower_ci"]
upper_ci = forecast["upper_ci"]

staffing = recommend_staffing(predicted)
supply = recommend_supply(predicted, upper_ci)

attendance = pd.read_csv(ATTENDANCE_PATH, parse_dates=["date"])
attendance = attendance.rename(columns={"date": "week_start_date"}).sort_values("week_start_date")
next_week_date = attendance["week_start_date"].max() + pd.Timedelta(days=7)
forecast_point = pd.DataFrame([
    {
        "week_start_date": next_week_date,
        "attendance": predicted,
        "notes": "next_week_forecast",
    }
])

chart_df = pd.concat([attendance, forecast_point], ignore_index=True)

fig = px.line(
    chart_df,
    x="week_start_date",
    y="attendance",
    title="Attendance History and Next-Week Forecast",
    markers=True,
    labels={"week_start_date": "Week Start", "attendance": "Attendance"},
)
fig.add_scatter(
    x=forecast_point["week_start_date"],
    y=forecast_point["attendance"],
    mode="markers+lines",
    line=dict(dash="dash", color="red"),
    marker=dict(size=10, color="red"),
    name="Forecast",
)

c1, c2, c3 = st.columns(3)
c1.metric("Predicted Attendance", predicted)
c2.metric("Confidence Range", f"{lower_ci}–{upper_ci}")
c3.metric("Recommended Staff", staffing["total_staff"])

st.plotly_chart(fig, use_container_width=True)

st.subheader("Staffing Plan")
st.write(staffing)

st.subheader("Supply Plan")
st.write(supply)
