import pandas as pd
from neo4j import GraphDatabase

# Neo4j配置
URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "YourPassword"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

# 读取前1000条
df = pd.read_parquet(
    "/home/developer/Downloads/train-00000-of-00002.parquet"
)

df = df.head(1000)

print("Loaded:", len(df))


def create_question(tx, row):

    tx.run(
        """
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


with driver.session() as session:

    for idx, row in df.iterrows():

        session.execute_write(
            create_question,
            row
        )

        if idx % 100 == 0:
            print(f"{idx} imported")

driver.close()

print("Finished")
