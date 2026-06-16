from pathlib import Path
import pandas as pd


DATA_PATH = Path("data/raw")


files = list(DATA_PATH.glob("*.csv"))


for file in files:

    print("\n" + "="*60)

    print("FILE:", file.name)


    df = pd.read_csv(file)


    print("\nShape:")
    print(df.shape)


    print("\nColumns:")
    print(df.columns.tolist())


    print("\nData Types:")
    print(df.dtypes)


    print("\nFirst 5 Rows:")
    print(df.head())