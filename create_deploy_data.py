import pandas as pd

df = pd.read_csv(
    "data/processed/cleaned_data_deploy.csv"
)

df.sample(
    100000,
    random_state=42
).to_csv(
    "data/processed/cleaned_data_deploy.csv",
    index=False
)

print("Deployment dataset created successfully!")