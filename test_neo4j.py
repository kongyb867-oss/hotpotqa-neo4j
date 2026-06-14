from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "YourPassword"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

with driver.session() as session:
    result = session.run("RETURN 'Neo4j Connected!' AS msg")

    for record in result:
        print(record["msg"])

driver.close()
