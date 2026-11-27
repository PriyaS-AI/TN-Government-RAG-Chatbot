
from langchain_community.document_loaders import WebBaseLoader

# Tamil Nadu Government scheme list
url = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="

# Load the webpage using LangChain
loader = WebBaseLoader(web_paths=(url,))

# Extract webpage content
documents = loader.load()

# Display extraction results
print("Website extraction successful!")
print("Total documents:", len(documents))

for document in documents:
    print("\nPage URL:", document.metadata.get("source"))
    print("\nExtracted content preview:")
    print(document.page_content[:2000])
