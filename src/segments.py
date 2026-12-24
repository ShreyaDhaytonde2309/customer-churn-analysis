import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("data/churn_scored.csv")
scaled = StandardScaler().fit_transform(data[["tenure", "MonthlyCharges"]])

sizes = range(2, 9)
inertia = [
    KMeans(n_clusters=size, n_init=10, random_state=42).fit(scaled).inertia_
    for size in sizes
]
plt.figure(figsize=(8, 4))
plt.plot(sizes, inertia, marker="o")
plt.title("Elbow method")
plt.xlabel("Number of clusters")
plt.ylabel("Inertia")
plt.tight_layout()
plt.savefig("charts/elbow.png", dpi=150)
plt.close()

model = KMeans(n_clusters=4, n_init=10, random_state=42)
data["Cluster"] = model.fit_predict(scaled)
data["Churned"] = (data["Churn"] == "Yes").astype(int)

summary = data.groupby("Cluster").agg(
    customers=("customerID", "count"),
    tenure=("tenure", "mean"),
    monthly_charges=("MonthlyCharges", "mean"),
    churn_rate=("Churned", "mean"),
)
summary["churn_rate"] = summary["churn_rate"] * 100
print(summary.round(1))

tenure_middle = data["tenure"].mean()
charges_middle = data["MonthlyCharges"].mean()
names = {
    cluster: (
        f"{'Loyal' if row['tenure'] > tenure_middle else 'New'}, "
        f"{'high' if row['monthly_charges'] > charges_middle else 'low'} charges"
    )
    for cluster, row in summary.iterrows()
}
data["Segment"] = data["Cluster"].map(names)

plt.figure(figsize=(8, 5))
for name, group in data.groupby("Segment"):
    plt.scatter(group["tenure"], group["MonthlyCharges"], s=8, alpha=0.5, label=name)
plt.title("Customer segments")
plt.xlabel("Tenure in months")
plt.ylabel("Monthly charges")
plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2)
plt.tight_layout()
plt.savefig("charts/segments.png", dpi=150)
plt.close()

data.drop(columns=["Cluster", "Churned"]).to_csv("data/churn_scored.csv", index=False)
print(data.groupby("Segment")["Churned"].agg(["count", "mean"]).round(3))
