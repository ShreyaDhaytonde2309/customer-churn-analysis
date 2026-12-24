from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("data/churn_clean.csv")
data["Churned"] = (data["Churn"] == "Yes").astype(int)
numbers = ["tenure", "MonthlyCharges", "TotalCharges"]
output = Path("charts")
output.mkdir(exist_ok=True)


def save(name):
    plt.tight_layout()
    plt.savefig(output / f"{name}.png", dpi=150)
    plt.close()


def churn_rate_chart(column, name):
    rate = data.groupby(column)["Churned"].mean().mul(100).sort_values()
    plt.figure(figsize=(8, 4))
    bars = plt.barh(rate.index, rate.values)
    plt.bar_label(bars, fmt="%.1f%%", padding=3)
    plt.xlim(0, rate.max() * 1.15)
    plt.xlabel("Churn rate (%)")
    plt.title(f"Churn rate by {name.lower()}")
    save(f"churn_by_{name.lower().replace(' ', '_')}")


def histogram(column, label):
    plt.figure(figsize=(8, 4))
    bins = pd.cut(data[column], bins=24, retbins=True)[1]
    for answer, group in data.groupby("Churn"):
        plt.hist(group[column], bins=bins, alpha=0.6, label=f"Churn: {answer}")
    plt.xlabel(label)
    plt.ylabel("Customers")
    plt.title(f"{label} by churn")
    plt.legend()
    save(f"{column.lower()}_histogram")


churn_rate_chart("Contract", "Contract")
churn_rate_chart("PaymentMethod", "Payment method")
churn_rate_chart("InternetService", "Internet service")
histogram("tenure", "Tenure in months")
histogram("MonthlyCharges", "Monthly charges")

correlation = data[numbers + ["Churned"]].corr()["Churned"].drop("Churned")
plt.figure(figsize=(8, 3))
bars = plt.barh(correlation.index, correlation.values)
plt.bar_label(bars, fmt="%.2f", padding=3)
plt.axvline(0, color="black", linewidth=0.8)
plt.xlim(-0.5, 0.5)
plt.title("Correlation with churn")
save("correlation")

print(data.groupby("Churn")[numbers].agg(["mean", "median"]).round(2).T)
print(correlation.round(2))
