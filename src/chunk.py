
from ingest import load_all_departments
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents():

    print("Loading extracted department information...")

    documents = load_all_departments()

    print("\nSplitting documents into chunks...")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    print("\n===================================")
    print("CHUNKING COMPLETED")
    print("===================================")
    print("Original documents:", len(documents))
    print("Total chunks:", len(chunks))

    print("\nFirst chunk preview:")
    print(chunks[0].page_content)

    print("\nFirst chunk metadata:")
    print(chunks[0].metadata)

    return chunks


if __name__ == "__main__":
    all_chunks = split_documents()

