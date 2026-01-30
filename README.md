# RAG-Based Question Answering System

A production-style Retrieval-Augmented Generation (RAG) API that allows users to upload documents and ask grounded questions using semantic search and a local LLM.

Built with FastAPI, FAISS vector store, background ingestion, and offline LLM inference via Ollama.

## Overview
This project implements a Retrieval-Augmented Generation (RAG) API that allows users to upload documents and ask grounded questions based on document content. The system uses embeddings, similarity search, and a local LLM for offline question answering.

## Features
- PDF and TXT document ingestion
- Chunking with overlap
- SentenceTransformer embeddings
- FAISS persistent vector store
- Similarity retrieval
- Local LLM inference using Ollama
- Background ingestion pipeline
- Rate limiting
- Retrieval latency tracking

## Setup

### Install dependencies
pip install -r requirements.txt

### Run API
uvicorn main:app --reload

### Run local LLM (first time only)
ollama pull llama3

## API Endpoints

POST /upload  
Upload a document (PDF or TXT)

POST /ask  
Ask a question grounded in uploaded documents

## Architecture

Upload → Chunk → Embed → FAISS  
Query → Retrieve → LLM → Answer

## Notes
- Embeddings are stored persistently
- Retrieval latency is logged
- System runs fully offline using Ollama
