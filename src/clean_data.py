import pandas as pd

data = pd.read_csv("data/Telco-Customer-Churn.csv")

data["TotalCharges"] = pd.to_numeric(data["TotalCharges"], errors="coerce")
print(f"Blank TotalCharges: {data['TotalCharges'].isna().sum()}")
data["TotalCharges"] = data["TotalCharges"].fillna(0)

data = data.replace({"No internet service": "No", "No phone service": "No"})
data["SeniorCitizen"] = data["SeniorCitizen"].map({0: "No", 1: "Yes"})
data = data.drop_duplicates(subset="customerID")

data.to_csv("data/churn_clean.csv", index=False)
print(f"Saved {len(data)} rows and {len(data.columns)} columns")
