from neo4j import GraphDatabase

NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "your_password"

driver = GraphDatabase.driver(
    NEO4J_URI,
    auth=(NEO4J_USER, NEO4J_PASSWORD)
)

def get_graph_insights(question):
    """
    Fetch related concepts from Neo4j based on user query.
    """

    with driver.session() as session:
        result = session.run(
            """
            MATCH (c:Concept)
            WHERE toLower(c.name) CONTAINS toLower($question)
            RETURN c.name AS concept
            """,
            question=question
        )

        insights = []
        for record in result:
            insights.append(record["concept"])

        return ", ".join(insights)