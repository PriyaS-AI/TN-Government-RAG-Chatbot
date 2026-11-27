
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from hybrid_retriever import hybrid_retrieve

load_dotenv()


def generate_answer(question):

    print("\nRetrieving information...")

    # Retrieve information from FAISS and Neo4j
    results = hybrid_retrieve(question)

    # Prepare FAISS context
    faiss_context = ""

    for item in results["faiss_results"]:
        faiss_context += f"""
Department: {item['department']}
Information: {item['content']}
Source: {item['source']}
"""

    # Prepare Neo4j context
    neo4j_context = ""

    for item in results["neo4j_results"]:
        neo4j_context += f"""
Node: {item['node_properties']}
Labels: {item['node_labels']}
Relationships: {item['relationships']}
"""

    # Combine both retrieval results
    context = f"""
FAISS VECTOR SEARCH RESULTS:
{faiss_context}

NEO4J KNOWLEDGE GRAPH RESULTS:
{neo4j_context}
"""

    print("\nGenerating answer using OpenAI...")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    prompt = f"""
You are a Tamil Nadu Government Schemes Assistant.

Answer the user's question using ONLY the retrieved
information provided below.

Instructions:
1. Give clear and simple answers.
2. Use headings and bullet points where appropriate.
3. Mention the department when the retrieved information
   supports it.
4. Do not invent eligibility criteria, subsidy amounts,
   application procedures or deadlines.
5. If the retrieved information does not contain the
   answer, clearly say that the information is not available
   in the retrieved records.
6. Distinguish scheme names from their benefits.
7. Include the source URL when available.

RETRIEVED INFORMATION:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    response = llm.invoke(prompt)

    print("\n===================================")
    print("TAMIL NADU GOVERNMENT CHATBOT")
    print("===================================")

    print("\nQuestion:", question)

    print("\nAnswer:")
    print(response.content)

    return response.content


if __name__ == "__main__":

    print("\n===================================")
    print("TAMIL NADU GOVERNMENT SCHEME CHATBOT")
    print("===================================")

    while True:

        question = input("\nAsk your question (type 'exit' to quit): ")

        if question.lower().strip() == "exit":
            print("\nThank you for using the chatbot!")
            break

        if not question.strip():
            print("Please enter a question.")
            continue

        try:
            generate_answer(question)

        except Exception as error:
            print("\nAn error occurred:", error)

