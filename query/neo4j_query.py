from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "YourPassword"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

def search_document(keyword):

    with driver.session() as session:

        result = session.run(
            """
            MATCH (d:Document)

            WHERE toLower(d.title)
                  CONTAINS toLower($keyword)

            RETURN d.title AS title

            LIMIT 20
            """,
            keyword=keyword
        )

        results = [dict(r) for r in result]

        return results


def search_question(keyword):

    with driver.session() as session:

        result = session.run(
            """
            MATCH (q:Question)
            WHERE toLower(q.text)
                  CONTAINS toLower($keyword)

            RETURN q.id AS id,
                   q.text AS text

            LIMIT 20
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

        record = result.single()

        if record:
            return dict(record)

        return None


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


def get_document_clusters():

    with driver.session() as session:

        result = session.run(
            """
            MATCH (q:Question)-[:SUPPORTED_BY]->(d:Document)

            RETURN
                d.title AS title,
                count(q) AS freq

            ORDER BY freq DESC

            LIMIT 20
            """
        )

        return [dict(r) for r in result]

def get_graph_data():

    with driver.session() as session:

        result = session.run("""
            MATCH (d:Document)-[:RELATED_TO]-(other)

            WITH d, count(other) AS degree

            ORDER BY degree DESC

            LIMIT 20

            MATCH (d)-[:RELATED_TO]-(x)

            RETURN DISTINCT
                d.title AS source,
                x.title AS target
        """)

        data = [dict(r) for r in result]

        print("graph edges:", len(data))

        return data
