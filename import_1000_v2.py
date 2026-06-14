import pandas as pd
from neo4j import GraphDatabase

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


def import_question(tx, row):

    # Question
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

    # Supporting Documents
    titles = row["supporting_facts"]["title"]

    for title in titles:

        tx.run(
            """
            MATCH (q:Question {id:$qid})

            MERGE (d:Document {title:$title})

            MERGE (q)-[:SUPPORTED_BY]->(d)
            """,
            qid=row["id"],
            title=str(title)
        )

    # Document ↔ Document
    titles = [str(t) for t in titles]

    for i in range(len(titles)):
        for j in range(i + 1, len(titles)):

            tx.run(
                """
                MERGE (d1:Document {title:$t1})
                MERGE (d2:Document {title:$t2})

                MERGE (d1)-[:CO_OCCUR]->(d2)
                """,
                t1=titles[i],
                t2=titles[j]
            )


with driver.session() as session:

    for idx, row in df.iterrows():

        session.execute_write(
            import_question,
            row
        )

        if idx % 100 == 0:
            print(idx)

driver.close()

print("Finished")
