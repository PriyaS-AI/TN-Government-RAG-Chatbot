
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from langchain_core.documents import Document

BASE_URL = "https://www.tn.gov.in/schemes.php"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def load_all_departments():

    session = requests.Session()
    session.headers.update(HEADERS)

    print("Connecting to Tamil Nadu Government website...")

    response = session.get(BASE_URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    department_links = {}
    
    for link in soup.find_all("a", href=True):

        href = link["href"]

        if "scheme_list.php" in href:

            department = link.get_text(" ", strip=True)
            department_url = urljoin(BASE_URL, href)

            if department and department_url not in department_links:
                department_links[department_url] = department

    print("Departments found:", len(department_links))

    documents = []
    failed_departments = []

    for department_url, department in department_links.items():

        print("\n" + "=" * 60)
        print("Department:", department)
        print("=" * 60)

        try:
            page = session.get(department_url, timeout=30)
            page.raise_for_status()

            page_soup = BeautifulSoup(page.text, "html.parser")

            # Extract readable text from the page
            for unwanted in page_soup(
                ["script", "style", "header", "footer", "nav"]
            ):
                unwanted.decompose()

            content = page_soup.get_text(
                separator="\n",
                strip=True
            )

            if not content:
                print("No content extracted.")
                failed_departments.append(department)
                continue

            # Create a LangChain Document
            doc = Document(
                page_content=content,
                metadata={
                    "department": department,
                    "source": department_url
                }
            )

            documents.append(doc)

            print("Extracted characters:", len(content))
            print("\nScheme information preview:")
            print(content[-2500:])

        except requests.RequestException as error:
            print("Failed to load:", error)
            failed_departments.append(department)

    print("\n" + "=" * 60)
    print("FINAL EXTRACTION REPORT")
    print("=" * 60)
    print("Total departments found:", len(department_links))
    print("Successfully extracted:", len(documents))
    print("Failed departments:", len(failed_departments))

    if failed_departments:
        print("Failed department names:", failed_departments)

    print("=" * 60)

    return documents


if __name__ == "__main__":
    all_documents = load_all_departments()

