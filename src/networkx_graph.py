
import os
import networkx as nx
from dotenv import load_dotenv
from langchain_neo4j import Neo4jGraph

load_dotenv()


def load_networkx_graph():

    print("Connecting to Neo4j AuraDB...")

    neo4j_graph = Neo4jGraph(
        url=os.getenv("NEO4J_URI"),
        username=os.getenv("NEO4J_USERNAME"),
        password=os.getenv("NEO4J_PASSWORD"),
        database=os.getenv("NEO4J_DATABASE", "neo4j")
    )

    print("Connected successfully!")

    # Create a directed graph that supports multiple relationships
    nx_graph = nx.MultiDiGraph()

    print("\nLoading nodes from Neo4j...")

    node_records = neo4j_graph.query("""
        MATCH (n)
        RETURN elementId(n) AS node_id,
               labels(n) AS labels,
               properties(n) AS properties
    """)

    for record in node_records:
        nx_graph.add_node(
            record["node_id"],
            labels=record["labels"],
            properties=record["properties"]
        )

    print("Total nodes loaded:", nx_graph.number_of_nodes())

    print("\nLoading relationships from Neo4j...")

    relationship_records = neo4j_graph.query("""
        MATCH (n)-[r]->(m)
        RETURN elementId(n) AS source_id,
               elementId(m) AS target_id,
               type(r) AS relationship_type,
               properties(r) AS properties
    """)

    for record in relationship_records:
        nx_graph.add_edge(
            record["source_id"],
            record["target_id"],
            relationship_type=record["relationship_type"],
            properties=record["properties"]
        )

    print("Total relationships loaded:", nx_graph.number_of_edges())

    print("\n===================================")
    print("NETWORKX GRAPH CREATED SUCCESSFULLY!")
    print("===================================")

    print("Nodes:", nx_graph.number_of_nodes())
    print("Relationships:", nx_graph.number_of_edges())

    print("\nSample nodes:")
    for node, attributes in list(nx_graph.nodes(data=True))[:5]:
        print(node, attributes)

    return nx_graph


if __name__ == "__main__":
    graph = load_networkx_graph()

