# 🇮🇳 Digital India Citizen Service Chatbot

### AI-Powered RAG + Knowledge Graph Based Government Service Assistant

---

## 📌 Overview

The **Digital India Citizen Service Chatbot** is an advanced AI-driven assistant designed to help citizens access information about Indian government services such as:

* PAN Card
* Aadhaar
* Passport
* Driving License
* Income Tax Services

This system integrates Retrieval-Augmented Generation (RAG), Knowledge Graphs, Large Language Models (LLMs), and Web Scraping to provide accurate and structured responses.

---

## 🧠 System Architecture

The chatbot follows a hybrid AI architecture:

### 1️⃣ Document Ingestion Layer

* Government documents are loaded.
* Text is chunked into meaningful segments.
* Embeddings are generated for semantic retrieval.

### 2️⃣ Vector Store (RAG Layer)

* Performs similarity search.
* Retrieves relevant context based on user query.

### 3️⃣ Knowledge Graph Layer

* Named entities extracted using spaCy.
* Entities stored in Neo4j.
* Enables relationship-based reasoning.

### 4️⃣ LLM Response Generation

* Powered by Groq API.
* Uses Llama 3 model for structured answer generation.
* Combines document context + graph insights.

### 5️⃣ Web Scraping Module

* Dynamically fetches updated service information.
* Ensures real-time responses.

### 6️⃣ Frontend Interface

* Built using Streamlit.
* Provides interactive chatbot UI.

---

## ⚙️ Technologies Used

* Python
* Neo4j
* Hugging Face Embeddings
* Groq LLM API
* LlamaIndex
* LangChain
* spaCy
* BeautifulSoup
* Streamlit

---

## 📁 Project Structure

```
Digital-India-Citizen-Service-Chatbot/
│
├── rag_knowledge_graph/
│   ├── pdf_rag_implementation.ipynb
│   ├── neo4j_graph_setup.py
│   ├── graph_queries.py
│
├── web_scraping_chatbot/
│   ├── web_scraping_implementation.ipynb
│   ├── scraper.py
│
├── app/
│   └── streamlit_app.py
│
├── storage_mini/
├── requirements.txt
└── README.md
```

---

## 🔍 How It Works

1. Documents are processed and indexed.
2. Entities are extracted and stored in Neo4j.
3. Embeddings are created for semantic search.
4. User query triggers:

   * Vector retrieval
   * Graph query
   * LLM synthesis
5. Final response is generated and displayed via Streamlit UI.

---

## 🚀 Key Features

* Hybrid RAG + Knowledge Graph architecture
* Context-aware AI responses
* Graph-based reasoning
* Real-time web scraping integration
* Modular and scalable design
* Interactive chatbot interface

---

## 🛠 Installation

### Clone Repository

```
git clone https://github.com/your-username/Digital-India-Citizen-Service-Chatbot.git
cd Digital-India-Citizen-Service-Chatbot
```

### Install Dependencies

```
pip install -r requirements.txt
```

### Setup Neo4j

* Install Neo4j Desktop
* Start local database
* Update credentials in configuration files

### Add Groq API Key

For Linux/Mac:

```
export GROQ_API_KEY="your_api_key"
```

For Windows:

```
setx GROQ_API_KEY "your_api_key"
```

---

## ▶️ Run Application

```
streamlit run app/streamlit_app.py
```

---

## 🧪 Example Queries

* How to apply for PAN card?
* What documents are required for passport?
* How to link Aadhaar with PAN?
* How to renew driving license?

---

## 🎯 Project Objective

To build an intelligent AI-based citizen support system that simplifies access to government services under the Digital India initiative.

---

## 🔮 Future Enhancements

* Multilingual support
* Voice-based chatbot
* Government API integration
* Cloud deployment
