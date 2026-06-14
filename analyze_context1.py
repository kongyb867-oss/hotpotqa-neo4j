from collections import Counter
import pandas as pd

df = pd.read_parquet(
    "/home/developer/Downloads/train-00000-of-00002.parquet"
)

df = df.head(1000)

counter = Counter()

for _, row in df.iterrows():

    context = row["context"]

    for title in context["title"]:
        counter[str(title)] += 1

print(counter.most_common(20))
