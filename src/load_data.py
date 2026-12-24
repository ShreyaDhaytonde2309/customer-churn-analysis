import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

load_dotenv()

url = URL.create(
    "mysql+pymysql",
    username="root",
    password=os.environ["MYSQL_ROOT_PASSWORD"],
    host="127.0.0.1",
    port=3307,
    database="churn",
)

data = pd.read_csv("data/Telco-Customer-Churn.csv")
data.to_sql("customers", create_engine(url), if_exists="replace", index=False)

print(f"Loaded {len(data)} rows")
