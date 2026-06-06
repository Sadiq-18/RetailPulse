import pandas as pd
from src.feature_engineering import create_features

# Load cleaned data
df = pd.read_csv("data/processed/cleaned_data_deploy.csv")

# Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create RFM dataset
rfm = create_features(df)

print("RFM Dataset Shape:")
print(rfm.shape)

print("\nFirst 5 Rows:")
print(rfm.head())

# Save RFM data
rfm.to_csv(
    "data/processed/rfm_data.csv"
)

print("\n✅ RFM Dataset Saved Successfully!")