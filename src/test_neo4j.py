
import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")
DATABASE = os.getenv("NEO4J_DATABASE", "neo4j")

try:
    driver = GraphDatabase.driver(
        URI,
        auth=(USERNAME, PASSWORD)
    )

    driver.verify_connectivity()

    with driver.session(database=DATABASE) as session:
        result = session.run(
            "RETURN 'Neo4j Connected Successfully!' AS message"
        )
        print(result.single()["message"])

    driver.close()

except Exception as error:
    print("Neo4j connection failed.")
    print("Error:", repr(error))

