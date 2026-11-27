
from chunk import split_documents
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()


def create_vectorstore():

    print("Loading document chunks...")

    chunks = split_documents()

    print("\nCreating OpenAI embeddings...")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    print("Creating FAISS vector database...")

    vectorstore = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vectorstore.save_local("faiss_index")

    print("\n===================================")
    print("FAISS VECTOR DATABASE CREATED!")
    print("Total chunks stored:", len(chunks))
    print("Saved location: faiss_index")
    print("===================================")

    return vectorstore


if __name__ == "__main__":
    vectorstore = create_vectorstore()

