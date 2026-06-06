import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Sales Dashboard")

df = pd.read_csv("data/processed/cleaned_data_deploy.csv")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# KPIs
total_revenue = df["Revenue"].sum()
total_orders = df["Invoice"].nunique()
total_customers = df["CustomerID"].nunique()

c1, c2, c3 = st.columns(3)

c1.metric("Total Revenue", f"${total_revenue:,.0f}")
c2.metric("Total Orders", total_orders)
c3.metric("Total Customers", total_customers)
st.markdown("---")
# Monthly Revenue Trend
st.subheader("Monthly Revenue Trend")

monthly_revenue = (
    df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"]
    .sum()
    .reset_index()
)

monthly_revenue["InvoiceDate"] = monthly_revenue["InvoiceDate"].astype(str)

fig = px.line(
    monthly_revenue,
    x="InvoiceDate",
    y="Revenue"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Monthly Sales Analysis
st.subheader("Monthly Sales Analysis")

monthly_orders = (
    df.groupby(df["InvoiceDate"].dt.to_period("M"))["Invoice"]
    .nunique()
    .reset_index()
)

monthly_orders["InvoiceDate"] = monthly_orders["InvoiceDate"].astype(str)

fig = px.bar(
    monthly_orders,
    x="InvoiceDate",
    y="Invoice"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Top Products
st.subheader("Top Products")

top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_products,
    x="Description",
    y="Revenue"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Country Wise Revenue
st.subheader("Country Wise Revenue")

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .reset_index()
)

fig = px.bar(
    country_revenue,
    x="Country",
    y="Revenue"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Top Countries Revenue
st.subheader("Top Countries By Revenue")

top_country = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_country,
    x="Country",
    y="Revenue"
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")
# Daily Sales Analysis
st.subheader("Daily Sales Analysis")

daily_sales = (
    df.groupby(df["InvoiceDate"].dt.date)["Revenue"]
    .sum()
    .reset_index()
)

fig = px.line(
    daily_sales,
    x="InvoiceDate",
    y="Revenue"
)

st.plotly_chart(fig, use_container_width=True)
csv = df.to_csv(index=False)

st.download_button(
    "Download Sales Report",
    csv,
    "sales_report.csv",
    "text/csv"
)