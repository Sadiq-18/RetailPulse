import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Inventory Dashboard")

inventory = pd.read_csv(
    "data/processed/inventory_recommendations.csv"
)
st.markdown("---")
# =====================================
# INVENTORY KPIs
# =====================================

products = len(inventory)

low_stock = len(
    inventory[
        inventory["Status"] == "Low Stock"
    ]
)

over_stock = len(
    inventory[
        inventory["Status"] == "Overstock"
    ]
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Inventory Status",
    "Active"
)

c2.metric(
    "Understock Alerts",
    low_stock
)

c3.metric(
    "Overstock Alerts",
    over_stock
)

# =====================================
# WHAT-IF ANALYSIS
# =====================================

st.subheader("What-If Analysis")

demand_change = st.slider(
    "Expected Demand Change (%)",
    -50,
    50,
    0
)

inventory["Adjusted_Demand"] = (
    inventory["Forecast_Demand"]
    * (1 + demand_change / 100)
)

inventory["Adjusted_Reorder"] = (
    inventory["Adjusted_Demand"]
    - inventory["Current_Stock"]
)

st.dataframe(
    inventory[
        [
            "Product",
            "Current_Stock",
            "Adjusted_Demand",
            "Adjusted_Reorder"
        ]
    ]
)

# =====================================
# STOCK STATUS CHART
# =====================================
st.markdown("---")
st.subheader("Stock Status Chart")

fig = px.bar(
    inventory,
    x="Product",
    y="Suggested_Reorder",
    color="Status",
    title="Inventory Status Analysis"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================
# SUGGESTED REORDER QUANTITY
# =====================================
st.markdown("---")
st.subheader(
    "Suggested Reorder Quantity"
)

st.dataframe(
    inventory[
        [
            "Product",
            "Suggested_Reorder"
        ]
    ]
)
st.markdown("---")
# =====================================
# INVENTORY RECOMMENDATIONS
# =====================================

st.subheader(
    "Inventory Recommendations"
)

st.dataframe(
    inventory
)
st.markdown("---")
# =====================================
# OVERSTOCK ALERTS
# =====================================

st.subheader(
    "Overstock Alerts"
)

overstock = inventory[
    inventory["Status"] == "Overstock"
]

if len(overstock) > 0:
    st.dataframe(overstock)
else:
    st.success(
        "No Overstock Products Found"
    )

# =====================================
# UNDERSTOCK ALERTS
# =====================================
st.markdown("---")
st.subheader(
    "Understock Alerts"
)

understock = inventory[
    inventory["Status"] == "Low Stock"
]

if len(understock) > 0:
    st.dataframe(understock)
else:
    st.success(
        "No Understock Products Found"
    )
st.markdown("---")
# =====================================
# PRODUCT DEMAND RECOMMENDATIONS
# =====================================

st.subheader(
    "Product Demand Recommendations"
)

st.dataframe(
    inventory[
        [
            "Product",
            "Forecast_Demand",
            "Suggested_Reorder",
            "Status"
        ]
    ]
)
st.markdown("---")
# =====================================
# DOWNLOAD REPORT
# =====================================

st.subheader(
    "Export Inventory Report"
)

csv = inventory.to_csv(
    index=False
)

st.download_button(
    label="Download Inventory Report",
    data=csv,
    file_name="inventory_report.csv",
    mime="text/csv"
)