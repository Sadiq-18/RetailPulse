import pandas as pd

from src.eda import (
    monthly_sales,
    top_products
)

df = pd.read_csv(
    "data/processed/cleaned_data_deploy.csv"
)

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"]
)

monthly_sales(df)

top_products(df)

print("EDA Charts Saved Successfully!")