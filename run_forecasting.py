import pandas as pd
import matplotlib.pyplot as plt
import joblib

from src.forecasting import sales_forecast

# Load cleaned data
df = pd.read_csv(
    "data/processed/cleaned_data_deploy.csv"
)

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"]
)

# Forecast
model, forecast = sales_forecast(df)

# Save forecast data
forecast.to_csv(
    "data/processed/forecast_data.csv",
    index=False
)

# Save model
joblib.dump(
    model,
    "models/prophet_model.pkl"
)

# Save graph
fig = model.plot(forecast)
plt.title("30-Day Sales Forecast")
plt.savefig(
    "reports/visuals/forecast_graph.png"
)

plt.show()

print("✅ Forecasting Completed!")
print("✅ Forecast Data Saved")
print("✅ Prophet Model Saved")
print("✅ Forecast Graph Saved")