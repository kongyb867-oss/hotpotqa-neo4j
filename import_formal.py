import pandas as pd
import time
from neo4j import GraphDatabase

# =========================
# Neo4j Config
# =========================

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "YourPassword"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

# =========================
# Load HotpotQA
# =========================

files = [
    "/home/developer/Downloads/train-00000-of-00002.parquet",
    "/home/developer/Downloads/train-00001-of-00002.parquet",
    "/home/developer/Downloads/validation-00000-of-00001.parquet"
]

print("=" * 60)
print("Loading datasets...")

df_list = []

for f in files:
    print("Loading:", f)

    tmp = pd.read_parquet(f)

    print("Rows:", len(tmp))

    df_list.append(tmp)

df = pd.concat(
    df_list,
    ignore_index=True
)

print("=" * 60)
print("Total Rows:", len(df))
print("=" * 60)

# =========================
# Import Function
# =========================

def import_record(tx, row):

    tx.run("""
        MERGE (q:Question {id:$qid})
        SET q.text=$question,
            q.type=$type,
            q.level=$level

        MERGE (a:Answer {text:$answer})

        MERGE (q)-[:HAS_ANSWER]->(a)
    """,
    qid=row["id"],
    question=row["question"],
    answer=row["answer"],
    type=row["type"],
    level=row["level"]
    )

    titles = list(set(
        str(t)
        for t in row["supporting_facts"]["title"]
    ))

    for title in titles:

        tx.run("""
            MATCH (q:Question {id:$qid})

            MERGE (d:Document {title:$title})

            MERGE (q)-[:SUPPORTED_BY]->(d)
        """,
        qid=row["id"],
        title=title
        )

# =========================
# Import Start
# =========================

start_time = time.time()

with driver.session() as session:

    for idx, row in df.iterrows():

        session.execute_write(
            import_record,
            row
        )

        if idx % 500 == 0:

            elapsed = time.time() - start_time

            print(
                f"{idx}/{len(df)} imported "
                f"({elapsed:.1f}s)"
            )

driver.close()

end_time = time.time()

print("=" * 60)
print("Finished")
print(f"Total Time: {end_time-start_time:.2f} seconds")
print("=" * 60)
