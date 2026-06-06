from prophet import Prophet

def sales_forecast(df):

    # Daily sales
    sales = df.groupby("InvoiceDate")["Revenue"].sum().reset_index()

    sales.columns = ["ds", "y"]

    model = Prophet()

    model.fit(sales)

    future = model.make_future_dataframe(
        periods=30
    )

    forecast = model.predict(future)

    return model, forecast