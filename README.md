# RAG Chatbot — FastAPI + GROQ + Pinecone

This repo demonstrates a Retrieval-Augmented Generation (RAG) chatbot using:

- Pinecone vector DB (semantic search)
- Groq (local LLM + embeddings)
- FastAPI backend

## Quickstart

1. Clone:

   ```
   bash
   git clone <this-repo>
   cd rag-api
   ```

2. Create venv & install:

   ```
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Fill .env based on .env.example:

   ```
   PINECONE_API_KEY (from Pinecone console)
   PINECONE_ENVIRONMENT
   GROQ_API_KEY

   ```
