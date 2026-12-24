# Customer Churn Analysis

Why telecom customers leave and who is at risk, using SQL, Python and Power BI on 7,043 customers.

## Findings

- 26.5% of customers left, taking 30.5% of monthly revenue.
- Month-to-month contracts churn at 42.7%, two-year contracts at 2.8%.
- Customers in their first 12 months churn at 47.4%.
- Electronic check users churn at 45.3%.
- New customers with high charges are the riskiest segment at 49.2%.

## Suggestions

- Offer a discount for moving from month-to-month to yearly contracts.
- Add onboarding support in the first year, starting with high-charge customers.
- Encourage automatic payment methods and check that churn falls.

## Model

| Model | Precision | Recall | F1 |
|---|---|---|---|
| Logistic Regression | 0.505 | 0.781 | 0.613 |
| Decision Tree | 0.500 | 0.807 | 0.618 |
| Random Forest | 0.527 | 0.797 | 0.634 |

![Churn rate by contract](charts/churn_by_contract.png)
![Customer segments](charts/segments.png)

## Run

Place `Telco-Customer-Churn.csv` in `data/`, copy `.env.example` to `.env` and set a password.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    docker compose up -d --wait
    python src/load_data.py
    docker compose exec -T db sh -c 'MYSQL_PWD="$MYSQL_ROOT_PASSWORD" mysql -uroot --table churn' < sql/churn_queries.sql
    python src/clean_data.py
    python src/charts.py
    python src/train_models.py
    python src/segments.py

For the dashboard, open `dashboard/churn_dashboard.pbip` in Power BI Desktop, set the `DataFile` parameter to the path of `data/churn_scored.csv` and refresh.
