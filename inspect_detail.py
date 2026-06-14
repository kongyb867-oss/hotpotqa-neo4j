import pandas as pd
import pprint

df = pd.read_parquet(
    "/home/developer/Downloads/train-00000-of-00002.parquet"
)

row = df.iloc[0]

print("QUESTION:")
print(row["question"])

print("\nANSWER:")
print(row["answer"])

print("\nSUPPORTING_FACTS:")
pprint.pp(row["supporting_facts"])

print("\nCONTEXT:")
pprint.pp(row["context"])
