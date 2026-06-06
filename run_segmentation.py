import pandas as pd
import matplotlib.pyplot as plt

from src.segmentation import customer_segmentation

rfm = pd.read_csv(
    "data/processed/rfm_data.csv"
)

rfm, model = customer_segmentation(rfm)

print(rfm["Cluster"].value_counts())

# Cluster Chart
rfm["Cluster"].value_counts().sort_index().plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Customer Segments")
plt.xlabel("Cluster")
plt.ylabel("Number of Customers")

plt.savefig(
    "reports/visuals/customer_segments.png"
)

plt.show()

rfm.to_csv(
    "data/processed/customer_segments.csv",
    index=False
)

print("✅ Segmentation Completed")