import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Forecast Dashboard")

forecast = pd.read_csv(
    "data/processed/forecast_data.csv"
)

# Future Demand KPI
future_demand = int(
    forecast["yhat"].tail(30).mean()
)

st.metric(
    "Average Future Demand",
    future_demand
)

# Sales Forecast Graph
st.subheader("Sales Forecast Graph")

fig = px.line(
    forecast,
    x="ds",
    y="yhat"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Seasonal Trend Analysis
st.subheader("Seasonal Trend Analysis")

fig = px.line(
    forecast.tail(120),
    x="ds",
    y="trend"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Forecast Comparison
st.subheader("Forecast Comparison")

comparison = forecast.tail(120)

fig = px.line(
    comparison,
    x="ds",
    y=["yhat", "trend"]
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Future Demand Prediction

st.subheader("Future Demand Prediction")

future_forecast = forecast.tail(30)

fig = px.line(
    future_forecast,
    x="ds",
    y="yhat",
    markers=True,
    title="Predicted Demand For Next 30 Days"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
csv = forecast.to_csv(index=False)

st.download_button(
    "Download Forecast Report",
    csv,
    "forecast_report.csv",
    "text/csv"
)