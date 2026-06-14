from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "YourPassword"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)


def search_question(keyword):

    with driver.session() as session:

        result = session.run(
            """
            MATCH (q:Question)
            WHERE toLower(q.text)
                  CONTAINS toLower($keyword)

            RETURN q.id AS id,
                   q.text AS text

            LIMIT 10
            """,
            keyword=keyword
        )

        return [dict(r) for r in result]


def search_document(keyword):

    with driver.session() as session:

        result = session.run(
            """
            MATCH (d:Document)
            WHERE toLower(d.title)
                  CONTAINS toLower($keyword)

            RETURN d.title AS title

            LIMIT 10
            """,
            keyword=keyword
        )

        return [dict(r) for r in result]


def get_question_detail(qid):

    with driver.session() as session:

        result = session.run(
            """
            MATCH (q:Question {id:$qid})

            OPTIONAL MATCH
            (q)-[:HAS_ANSWER]->(a:Answer)

            OPTIONAL MATCH
            (q)-[:SUPPORTED_BY]->(d:Document)

            RETURN
                q.text AS question,
                a.text AS answer,
                collect(d.title) AS documents
            """,
            qid=qid
        )

        return result.single()


def multi_hop_query(doc_title):

    with driver.session() as session:

        result = session.run(
            """
            MATCH
            (d1:Document {title:$title})
            <-[:SUPPORTED_BY]-
            (q:Question)
            -[:SUPPORTED_BY]->
            (d2:Document)

            WHERE d1 <> d2

            RETURN
                d1.title AS source,
                q.text AS question,
                d2.title AS target

            LIMIT 20
            """,
            title=doc_title
        )

        return [dict(r) for r in result]


print("===== Question Search =====")
print(search_question("magazine"))

print("\n===== Document Search =====")
print(search_document("Marvel"))
print("\n===== Question Detail =====")

detail = get_question_detail(
    "5a7a06935542990198eaf050"
)

print(detail)

print("\n===== Multi Hop =====")

result = multi_hop_query(
    "First for Women"
)

for item in result:
    print(item)

