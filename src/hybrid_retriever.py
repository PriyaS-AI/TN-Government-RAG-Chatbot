
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_neo4j import Neo4jGraph

load_dotenv()

# Locate the existing FAISS index
PROJECT_DIR = Path(__file__).resolve().parent.parent
FAISS_INDEX_PATH = PROJECT_DIR / "faiss_index"


def retrieve_from_faiss(question, k=4):

    print("\nSearching FAISS vector database...")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    vectorstore = FAISS.load_local(
        str(FAISS_INDEX_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    documents = vectorstore.similarity_search(
        question,
        k=k
    )

    results = []

    for doc in documents:
        results.append({
            "content": doc.page_content,
            "department": doc.metadata.get("department", "Unknown"),
            "source": doc.metadata.get("source", "Unknown")
        })

    return results


def retrieve_from_neo4j(question):

    print("\nSearching Neo4j knowledge graph...")

    graph = Neo4jGraph(
        url=os.getenv("NEO4J_URI"),
        username=os.getenv("NEO4J_USERNAME"),
        password=os.getenv("NEO4J_PASSWORD"),
        database=os.getenv("NEO4J_DATABASE", "neo4j")
    )

    # Extract useful search terms from the question
    keywords = [
        word.lower()
        for word in re.findall(r"[a-zA-Z0-9]+", question)
        if len(word) > 2
    ]

    if not keywords:
        return []

    query = """
    MATCH (n)
    WHERE any(keyword IN $keywords
        WHERE toLower(coalesce(toString(n.id), '')) CONTAINS keyword)

    OPTIONAL MATCH (n)-[r]-(m)

    RETURN
        labels(n) AS node_labels,
        properties(n) AS node_properties,
        collect(DISTINCT {
            relationship: type(r),
            related_node: properties(m),
            related_labels: labels(m)
        })[0..10] AS relationships

    LIMIT 10
    """

    results = graph.query(
        query,
        params={"keywords": keywords}
    )

    return results


def hybrid_retrieve(question):

    print("\n===================================")
    print("HYBRID RETRIEVAL STARTED")
    print("===================================")

    faiss_results = retrieve_from_faiss(question)

    neo4j_results = retrieve_from_neo4j(question)

    print("\n===================================")
    print("HYBRID RETRIEVAL COMPLETED")
    print("===================================")

    print("FAISS results:", len(faiss_results))
    print("Neo4j results:", len(neo4j_results))

    return {
        "question": question,
        "faiss_results": faiss_results,
        "neo4j_results": neo4j_results
    }


if __name__ == "__main__":

    question = input(
        "\nEnter your Tamil Nadu Government scheme question: "
    )

    results = hybrid_retrieve(question)

    print("\n========== FAISS RESULTS ==========")

    for index, result in enumerate(results["faiss_results"], 1):
        print(f"\nResult {index}")
        print("Department:", result["department"])
        print("Content:", result["content"][:500])
        print("Source:", result["source"])

    print("\n========== NEO4J RESULTS ==========")

    for index, result in enumerate(results["neo4j_results"], 1):
        print(f"\nResult {index}")
        print("Node:", result["node_properties"])
        print("Labels:", result["node_labels"])
        print("Relationships:", result["relationships"])


