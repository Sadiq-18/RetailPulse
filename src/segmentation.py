from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def customer_segmentation(rfm):

    scaler = StandardScaler()

    scaled_data = scaler.fit_transform(
        rfm[["Recency", "Frequency", "Monetary"]]
    )

    model = KMeans(
        n_clusters=5,
        random_state=42,
        n_init=10
    )

    rfm["Cluster"] = model.fit_predict(
        scaled_data
    )

    return rfm, model