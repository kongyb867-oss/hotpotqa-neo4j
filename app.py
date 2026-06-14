from flask import Flask
from flask import render_template
from flask import request

from query.neo4j_query import (
    search_question,
    search_document,
    get_question_detail,
    multi_hop_query,
    get_document_clusters,
    get_graph_data
)

app = Flask(__name__)

@app.route("/")
def home():

    return render_template(
        "index.html"
    )

@app.route("/search_question")
def search_q():

    keyword = request.args.get(
        "keyword",
        ""
    )

    results = search_question(
        keyword
    )

    return render_template(
        "result.html",
        keyword=keyword,
        results=results
    )

@app.route("/question/<qid>")
def question_detail(qid):

    detail = get_question_detail(
        qid
    )

    return render_template(
        "detail.html",
        detail=detail
    )

@app.route("/multihop")
def multihop():

    return render_template(
        "multihop.html"
    )

@app.route("/multihop_result")
def multihop_result():

    title = request.args.get(
        "title",
        ""
    )

    results = multi_hop_query(
        title
    )

    return render_template(
        "multihop_result.html",
        title=title,
        results=results
    )

@app.route("/search_document")
def search_doc():

    keyword = request.args.get(
        "keyword",
        ""
    )

    results = search_document(
        keyword
    )

    return render_template(
        "document_result.html",
        keyword=keyword,
        results=results
    )

@app.route("/cluster")
def cluster():

    results = get_document_clusters()

    return render_template(
        "cluster.html",
        results=results
    )

@app.route("/graph")
def graph():

    data = get_graph_data()

    return render_template(
        "graph.html",
        graph_data=data
    )

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )

