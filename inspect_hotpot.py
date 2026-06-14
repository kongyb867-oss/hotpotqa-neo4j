import pandas as pd

files = [
    "/home/developer/Downloads/train-00000-of-00002.parquet",
    "/home/developer/Downloads/train-00001-of-00002.parquet",
    "/home/developer/Downloads/validation-00000-of-00001.parquet"
]

for file in files:
    print("=" * 80)
    print(file)

    df = pd.read_parquet(file)

    print("Rows:", len(df))
    print("Columns:")
    print(df.columns.tolist())

    print("\nFirst Sample:")
    print(df.iloc[0])
    print()
