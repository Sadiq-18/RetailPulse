import pandas as pd

def inventory_recommendation():

    forecast = pd.read_csv(
        "data/processed/forecast_data.csv"
    )

    inventory = pd.DataFrame({
        "Product": ["Product A", "Product B", "Product C"],
        "Current_Stock": [100, 50, 20]
    })

    avg_demand = int(
        forecast["yhat"].tail(30).mean()
    )

    inventory["Forecast_Demand"] = avg_demand

    inventory["Suggested_Reorder"] = (
        inventory["Forecast_Demand"]
        - inventory["Current_Stock"]
    )

    inventory["Status"] = inventory[
        "Suggested_Reorder"
    ].apply(
        lambda x: "Low Stock"
        if x > 0 else "Overstock"
    )

    return inventory