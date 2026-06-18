import os
import pandas as pd
from sqlalchemy import create_engine, text
from pathlib import Path


DB_PATH = "data/db/bluestock_mf.db"

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
    print("Old database removed")


Path("data/db").mkdir(
    parents=True,
    exist_ok=True
)


engine = create_engine(
    f"sqlite:///{DB_PATH}"
)


# Load schema

with open("sql/schema.sql","r") as file:
    schema = file.read()


with engine.connect() as conn:
    for command in schema.split(";"):
        if command.strip():
            conn.execute(text(command))


# Load datasets

fund = pd.read_csv(
    "data/raw/01_fund_master.csv"
)


nav = pd.read_csv(
    "data/processed/nav_clean.csv"
)


txn = pd.read_csv(
    "data/processed/transactions_clean.csv"
)


perf = pd.read_csv(
    "data/processed/performance_clean.csv"
)


aum = pd.read_csv(
    "data/raw/03_aum_by_fund_house.csv"
)



fund.to_sql(
    "dim_fund",
    engine,
    if_exists="append",
    index=False
)


nav.to_sql(
    "fact_nav",
    engine,
    if_exists="append",
    index=False
)


txn.to_sql(
    "fact_transactions",
    engine,
    if_exists="append",
    index=False
)


perf.to_sql(
    "fact_performance",
    engine,
    if_exists="append",
    index=False
)


aum.to_sql(
    "fact_aum",
    engine,
    if_exists="append",
    index=False
)


print("Database loaded successfully")