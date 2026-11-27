
from dotenv import load_dotenv
load_dotenv()

import os
from langchain_openai import ChatOpenAI
from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_neo4j import Neo4jGraph

from chunk import split_documents


def extract_knowledge_graph():

    print("Loading government scheme documents...")

    chunks = split_documents()

    print("Total chunks:", len(chunks))

    print("\nInitializing OpenAI model...")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    print("\nInitializing Knowledge Graph Transformer...")

    graph_transformer = LLMGraphTransformer(llm=llm)

    print("\nExtracting entities and relationships...")

    graph_documents = graph_transformer.convert_to_graph_documents(chunks)

    print("\nKnowledge graph extraction complete!")
    print("Total graph documents:", len(graph_documents))

    return graph_documents


def save_to_neo4j(graph_documents):

    print("\nConnecting to Neo4j AuraDB...")

    graph = Neo4jGraph(
        url=os.getenv("NEO4J_URI"),
        username=os.getenv("NEO4J_USERNAME"),
        password=os.getenv("NEO4J_PASSWORD"),
        database=os.getenv("NEO4J_DATABASE", "neo4j")
    )

    print("Neo4j Connected Successfully!")

    print("\nSaving knowledge graph to Neo4j...")

    graph.add_graph_documents(
        graph_documents,
        baseEntityLabel=True,
        include_source=False
    )

    print("\n===================================")
    print("KNOWLEDGE GRAPH SAVED SUCCESSFULLY!")
    print("Graph documents processed:", len(graph_documents))
    print("===================================")


if __name__ == "__main__":

    graph_documents = extract_knowledge_graph()

    save_to_neo4j(graph_documents)

