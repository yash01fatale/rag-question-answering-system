# RAG Question Answering System

## Setup
pip install -r requirements.txt
uvicorn main:app --reload

## Upload document
POST /upload

## Ask question
POST /ask

## Architecture
See docs/system_explanation.md

Client
  ↓
FastAPI Server
  ↓
Upload API ──> Background Ingestion
                  ↓
             Chunking
                  ↓
             Embeddings
                  ↓
               FAISS
                  ↑
Question API → Retrieval → LLM → Answer
