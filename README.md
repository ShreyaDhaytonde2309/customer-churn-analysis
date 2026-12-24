# Customer Churn Analysis

Finds why customers leave and which customers are at risk.

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env

Set a password in `.env` and place `Telco-Customer-Churn.csv` in `data/`.

## SQL analysis

    docker compose up -d --wait
    python src/load_data.py
    docker compose exec -T db sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysql -uroot --table churn' < sql/churn_queries.sql

## Data cleaning

    python src/clean_data.py

- Blank `TotalCharges` values belong to customers with zero tenure and are set to 0.
- "No internet service" and "No phone service" are merged into "No".
- `SeniorCitizen` is changed from 0/1 to No/Yes.

## Charts

    python src/charts.py

![Churn rate by contract](charts/churn_by_contract.png)

## Churn models

    python src/train_models.py

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Logistic Regression | 0.739 | 0.505 | 0.781 | 0.613 |
| Decision Tree | 0.735 | 0.500 | 0.807 | 0.618 |
| Random Forest | 0.756 | 0.527 | 0.797 | 0.634 |

Random Forest has the best F1 score and is used to score customers.

## Customer segments

    python src/segments.py

K-Means on tenure and monthly charges, with 4 clusters chosen by the elbow method.

| Segment | Customers | Churn rate |
|---|---|---|
| New, high charges | 2204 | 49.2% |
| New, low charges | 1732 | 24.5% |
| Loyal, high charges | 1952 | 15.6% |
| Loyal, low charges | 1155 | 4.8% |

![Customer segments](charts/segments.png)

## Dashboard

1. Run the cleaning, model and segment scripts to create `data/churn_scored.csv`.
2. Open `dashboard/churn_dashboard.pbip` in Power BI Desktop on Windows.
3. Under Transform data, Edit parameters, set `DataFile` to the full path of the CSV.
4. Click Refresh.
