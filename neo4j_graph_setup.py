from neo4j import GraphDatabase
import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Neo4j credentials
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "your_password"

driver = GraphDatabase.driver(
    NEO4J_URI,
    auth=(NEO4J_USER, NEO4J_PASSWORD)
)

def populate_graph(documents):
    """
    Extract named entities from documents and store them in Neo4j.
    """

    with driver.session() as session:
        for doc in documents:
            nlp_doc = nlp(doc.text)

            for ent in nlp_doc.ents:
                session.run(
                    "MERGE (:Concept {name: $name, label: $label})",
                    name=ent.text,
                    label=ent.label_
                )

    print("Knowledge graph populated successfully.")