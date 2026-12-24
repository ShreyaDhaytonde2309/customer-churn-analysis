import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv("data/churn_clean.csv")
features = pd.get_dummies(data.drop(columns=["customerID", "Churn"]), drop_first=True)
target = (data["Churn"] == "Yes").astype(int)

x_train, x_test, y_train, y_test = train_test_split(
    features, target, test_size=0.2, stratify=target, random_state=42
)

models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(class_weight="balanced", max_iter=1000),
    ),
    "Decision Tree": DecisionTreeClassifier(
        max_depth=5, class_weight="balanced", random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=300, max_depth=8, class_weight="balanced", random_state=42
    ),
}

results = []
for name, model in models.items():
    model.fit(x_train, y_train)
    predicted = model.predict(x_test)
    results.append(
        {
            "model": name,
            "accuracy": accuracy_score(y_test, predicted),
            "precision": precision_score(y_test, predicted),
            "recall": recall_score(y_test, predicted),
            "f1": f1_score(y_test, predicted),
        }
    )

results = pd.DataFrame(results).set_index("model").round(3)
print(results)

best_name = results["f1"].idxmax()
best = models[best_name]
print(f"Best model by F1: {best_name}")

ConfusionMatrixDisplay.from_estimator(
    best, x_test, y_test, display_labels=["Stayed", "Left"], cmap="Blues"
)
plt.title(f"Confusion matrix: {best_name}")
plt.tight_layout()
plt.savefig("charts/confusion_matrix.png", dpi=150)
plt.close()

importance = pd.Series(
    models["Random Forest"].feature_importances_, index=features.columns
)
importance = importance.nlargest(10).sort_values()
plt.figure(figsize=(8, 5))
plt.barh(importance.index, importance.values)
plt.title("Top 10 churn factors")
plt.xlabel("Importance")
plt.tight_layout()
plt.savefig("charts/feature_importance.png", dpi=150)
plt.close()

data["ChurnProbability"] = best.predict_proba(features)[:, 1].round(3)
data["RiskLevel"] = pd.cut(
    data["ChurnProbability"],
    bins=[0, 0.4, 0.7, 1],
    labels=["Low", "Medium", "High"],
    include_lowest=True,
)
data.to_csv("data/churn_scored.csv", index=False)
