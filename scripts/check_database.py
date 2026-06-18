from sqlalchemy import create_engine, text

engine = create_engine(
    "sqlite:///data/db/bluestock_mf.db"
)

tables = [
    "dim_fund",
    "fact_nav",
    "fact_performance",
    "fact_aum",
    "fact_transactions"
]


with engine.connect() as conn:

    for table in tables:

        result = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        )

        count = result.scalar()

        print(table, ":", count)