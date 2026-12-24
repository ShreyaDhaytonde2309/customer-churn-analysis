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
