import pandas as pd
from collections import Counter

df = pd.read_parquet(
    "/home/developer/Downloads/train-00000-of-00002.parquet"
)

df = df.head(1000)

counter = Counter()

for _, row in df.iterrows():

    facts = row["supporting_facts"]

    for title in facts["title"]:
        counter[str(title)] += 1

print("Top 20 documents:\n")

for doc, cnt in counter.most_common(20):
    print(f"{doc}: {cnt}")
