from sqlalchemy import create_engine, text
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


DB_PATH = os.path.join(
    BASE_DIR,
    "data",
    "db",
    "bluestock_mf.db"
)


engine = create_engine(
    f"sqlite:///{DB_PATH}"
)


queries = {

"Total Funds":

"""
SELECT COUNT(*) 
FROM dim_fund;
""",


"Top 10 Performing Funds":

"""
SELECT 
scheme_name,
return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;
""",


"Average Return By Category":

"""
SELECT
category,
AVG(return_5yr_pct)
FROM fact_performance
GROUP BY category;
""",


"Total AUM By Fund House":

"""
SELECT
fund_house,
SUM(aum_crore)
FROM fact_aum
GROUP BY fund_house
ORDER BY SUM(aum_crore) DESC;
""",


"Transaction Count":

"""
SELECT
transaction_type,
COUNT(*)
FROM fact_transactions
GROUP BY transaction_type;
"""

}



with engine.connect() as conn:

    print("DATABASE:")
    print(DB_PATH)


    for title, query in queries.items():

        print("\n")
        print("="*50)
        print(title)
        print("="*50)


        result = conn.execute(text(query))


        for row in result:
            print(row)