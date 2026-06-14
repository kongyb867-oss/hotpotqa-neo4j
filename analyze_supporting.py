import pandas as pd

df = pd.read_parquet(
    "/home/developer/Downloads/train-00000-of-00002.parquet"
)

df = df.head(1000)

doc_titles = set()

for _, row in df.iterrows():

    facts = row["supporting_facts"]

    titles = facts["title"]

    for title in titles:
        doc_titles.add(str(title))

print("Unique documents:", len(doc_titles))

print("\nFirst 20 documents:\n")

for doc in list(doc_titles)[:20]:
    print(doc)
