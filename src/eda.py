import matplotlib.pyplot as plt

def monthly_sales(df):

    monthly_sales = df.groupby(
        df["InvoiceDate"].dt.to_period("M")
    )["Revenue"].sum()

    plt.figure(figsize=(12,6))

    monthly_sales.plot(marker="o")

    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")

    plt.grid(True)

    plt.savefig(
        "reports/visuals/sales_trend.png",
        bbox_inches="tight"
    )

    plt.close()


def top_products(df):

    top_products = (
        df.groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12,6))

    top_products.plot(kind="bar")

    plt.title("Top 10 Products")
    plt.ylabel("Revenue")

    plt.savefig(
        "reports/visuals/top_products.png",
        bbox_inches="tight"
    )

    plt.close()