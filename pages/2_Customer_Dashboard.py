import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Customer Dashboard")

rfm = pd.read_csv(
    "data/processed/customer_segments.csv"
)
st.markdown("---")
# =====================================
# RFM ANALYSIS
# =====================================

st.subheader("RFM Analysis")

avg_recency = round(
    rfm["Recency"].mean(),
    2
)

avg_frequency = round(
    rfm["Frequency"].mean(),
    2
)

avg_monetary = round(
    rfm["Monetary"].mean(),
    2
)

rfm["Rolling_Frequency"] = (
    rfm["Frequency"]
    .rolling(
        window=50,
        min_periods=1
    )
    .mean()
)

avg_rolling_frequency = round(
    rfm["Rolling_Frequency"].mean(),
    2
)

rfm["CLV"] = (
    rfm["Frequency"]
    * rfm["Monetary"]
)

avg_clv = int(
    rfm["CLV"].mean()
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Average Recency",
    avg_recency
)

c2.metric(
    "Average Frequency",
    avg_frequency
)

c3.metric(
    "Average Monetary",
    f"${avg_monetary:,.2f}"
)

c4, c5 = st.columns(2)

c4.metric(
    "Rolling Avg Purchase Frequency",
    avg_rolling_frequency
)

c5.metric(
    "Average Customer Lifetime Value",
    f"${avg_clv:,}"
)

st.markdown("---")
# =====================================
# CUSTOMER SEGMENT DISTRIBUTION
# =====================================

st.subheader(
    "Customer Segment Distribution"
)

cluster_count = (
    rfm["Cluster"]
    .value_counts()
    .reset_index()
)

cluster_count.columns = [
    "Cluster",
    "Customers"
]

fig = px.bar(
    cluster_count,
    x="Cluster",
    y="Customers",
    title="Customer Segment Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
st.markdown("---")
# =====================================
# CLUSTER VISUALIZATION
# =====================================

st.subheader(
    "Cluster Visualization"
)

fig = px.scatter(
    rfm,
    x="Frequency",
    y="Monetary",
    color="Cluster",
    title="Customer Cluster Visualization"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
st.markdown("---")
# =====================================
# CUSTOMER SPENDING INSIGHTS
# =====================================

st.subheader(
    "Customer Spending Insights"
)

fig = px.box(
    rfm,
    x="Cluster",
    y="Monetary",
    title="Customer Spending Insights"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
# =====================================
# CHURN RISK ANALYSIS
# =====================================
st.markdown("---")
st.subheader(
    "Churn Risk Analysis"
)

# Business Labels

rfm["Customer_Status"] = "Loyal Customers"

rfm.loc[
    rfm["Recency"] > 90,
    "Customer_Status"
] = "At Risk Customers"

rfm.loc[
    (rfm["Recency"] > 30)
    &
    (rfm["Recency"] <= 90),
    "Customer_Status"
] = "Potential Churn Customers"

status_count = (
    rfm["Customer_Status"]
    .value_counts()
    .reset_index()
)

status_count.columns = [
    "Customer Status",
    "Customers"
]

# KPI Cards

high_risk = len(
    rfm[
        rfm["Customer_Status"]
        ==
        "At Risk Customers"
    ]
)

medium_risk = len(
    rfm[
        rfm["Customer_Status"]
        ==
        "Potential Churn Customers"
    ]
)

loyal = len(
    rfm[
        rfm["Customer_Status"]
        ==
        "Loyal Customers"
    ]
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "At Risk Customers",
    high_risk
)

c2.metric(
    "Potential Churn",
    medium_risk
)

c3.metric(
    "Loyal Customers",
    loyal
)

# Pie Chart

fig = px.pie(
    status_count,
    names="Customer Status",
    values="Customers",
    title="Customer Risk Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
st.markdown("---")
# Bar Chart

fig = px.bar(
    status_count,
    x="Customer Status",
    y="Customers",
    title="Customer Categories"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================
# CLASSIFICATION MODEL PERFORMANCE
# =====================================
st.markdown("---")
st.subheader(
    "Classification Model Performance"
)

metrics = pd.read_csv(
    "data/processed/churn_metrics.csv"
)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Accuracy",
    f"{metrics.iloc[0]['Value']:.2f}"
)

c2.metric(
    "Precision",
    f"{metrics.iloc[1]['Value']:.2f}"
)

c3.metric(
    "Recall",
    f"{metrics.iloc[2]['Value']:.2f}"
)

c4.metric(
    "F1 Score",
    f"{metrics.iloc[3]['Value']:.2f}"
)

c5.metric(
    "AUC ROC",
    f"{metrics.iloc[4]['Value']:.2f}"
)

fig = px.bar(
    metrics,
    x="Metric",
    y="Value",
    title="Random Forest Classification Metrics"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
csv = rfm.to_csv(index=False)

st.download_button(
    "Download Customer Report",
    csv,
    "customer_report.csv",
    "text/csv"
)