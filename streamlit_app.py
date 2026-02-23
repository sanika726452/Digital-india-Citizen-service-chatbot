import streamlit as st
from rag_knowledge_graph.graph_queries import get_graph_insights
from web_scraping_chatbot.scraper import scrape_pan_services

st.set_page_config(page_title="Digital India AI Chatbot")

st.title("🇮🇳 Digital India Citizen Service Chatbot")

query = st.text_input("Ask your question")

if query:

    query_lower = query.lower()

    if "pan" in query_lower:
        response = scrape_pan_services()
    else:
        response = get_graph_insights(query)

    st.subheader("Response")
    st.write(response)
    