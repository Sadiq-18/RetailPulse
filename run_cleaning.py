from src.data_cleaning import clean_data

df = clean_data("data/raw/online_retail.csv.xlsx")

print("Dataset Shape After Cleaning:")
print(df.shape)

df.to_csv(
    "data/processed/cleaned_data_deploy.csv",
    index=False
)

print("Cleaning completed successfully!")
print(df.head())