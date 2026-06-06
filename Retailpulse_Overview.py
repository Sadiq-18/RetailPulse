import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="RetailPulse",
    page_icon=" ",
    layout="wide"
)

df = pd.read_csv(
    "data/processed/cleaned_data_deploy.csv"
)
st.sidebar.title("RetailPulse")

st.sidebar.markdown(
    "Customer Analytics & Demand Forecasting"
)
st.title(
    " RetailPulse"
)

st.subheader(
    "Customer Analytics & Demand Forecasting Platform"
)

st.markdown("---")

# KPIs

revenue = int(
    df["Revenue"].sum()
)

customers = df["CustomerID"].nunique()

orders = df["Invoice"].nunique()

products = df["Description"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Revenue",
    f"${revenue:,}"
)

c2.metric(
    "Customers",
    customers
)

c3.metric(
    "Orders",
    orders
)

c4.metric(
    "Products",
    products
)

st.markdown("---")

st.header("Business Objectives")

st.markdown("""
- Analyze retail sales performance
- Understand customer purchasing behavior
- Identify customer retention risks
- Forecast future demand trends
- Optimize inventory decisions
- Support data-driven business decisions
""")

st.header("Dashboard Modules")

col1, col2 = st.columns(2)

with col1:
    st.info("""
     Sales Dashboard

    Revenue Trends

    Country Performance

    Top Products

    Daily Sales Analysis
    """)

    st.info("""
    Customer Dashboard

    RFM Analysis

    Customer Segmentation

    Churn Risk Analysis

    Customer Lifetime Value
    """)

with col2:
    st.info("""
     Forecast Dashboard

    Future Demand Prediction

    Forecast Comparison

    Seasonal Trend Analysis
    """)

    st.info("""
    Inventory Dashboard

    Inventory Status

    Reorder Recommendations

    What-If Analysis

    Stock Alerts
    """)

st.markdown("---")

st.success(
    "Use the navigation menu on the left to explore each analytics dashboard."
)