import pandas as pd

def clean_data(file_path):

    # Read Excel file
    df = pd.read_excel(file_path)

    # Remove missing CustomerID
    df = df.dropna(subset=['CustomerID'])

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove negative quantities
    df = df[df['Quantity'] > 0]

    # Remove negative prices
    df = df[df['Price'] > 0]

    # Convert date column
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Create Revenue column if not already present
    if 'Revenue' not in df.columns:
        df['Revenue'] = df['Quantity'] * df['Price']

    return df