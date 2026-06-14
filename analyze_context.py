import pandas as pd

df = pd.read_parquet(
    "/home/developer/Downloads/train-00000-of-00002.parquet"
)

df = df.head(1000)

docs = set()

for _, row in df.iterrows():

    context = row["context"]

    for title in context["title"]:
        docs.add(str(title))

print("Unique Context Documents:", len(docs))
