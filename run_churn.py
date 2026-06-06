import pandas as pd
import joblib

from src.churn import churn_model

rfm = pd.read_csv(
    "data/processed/rfm_data.csv"
)

(
    model,
    accuracy,
    precision,
    recall,
    f1,
    auc
) = churn_model(rfm)

joblib.dump(
    model,
    "models/churn_model.pkl"
)

metrics = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "AUC ROC"
    ],
    "Value": [
        accuracy,
        precision,
        recall,
        f1,
        auc
    ]
})

metrics.to_csv(
    "data/processed/churn_metrics.csv",
    index=False
)

print("\nModel Evaluation")
print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")
print(f"AUC ROC  : {auc:.4f}")

print("\nModel Saved Successfully")