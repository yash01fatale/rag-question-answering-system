RAG-Based Question Answering System – System Explanation

This project implements a Retrieval-Augmented Generation (RAG) pipeline that allows users to upload documents and query them using semantic search and a local large language model.

Chunking Strategy

Documents are split into chunks of 500 characters with a 50-character overlap.

This chunk size was chosen because:

Large enough to preserve semantic meaning

Small enough for accurate embedding

Overlap prevents context loss at boundaries

Improves retrieval continuity

This balances precision and recall in vector search.

Retrieval Pipeline

Document uploaded via API

Background ingestion splits text into chunks

Chunks embedded using SentenceTransformer

Embeddings stored in FAISS vector store

Query embedded and compared via similarity search

Top chunks passed to LLM

LLM generates grounded answer

This ensures answers are context-aware and not hallucinated.

Retrieval Failure Case Observed

When a key sentence was split across chunk boundaries, retrieval sometimes returned incomplete context.

This resulted in partial answers.

Overlap chunking reduced this issue significantly by preserving continuity.

Metric Tracked

Retrieval latency was tracked in the retriever module.

Average latency observed:

~0.3–1.2 seconds depending on document size

This metric ensures system responsiveness and helps identify bottlenecks.

Local LLM Integration

The system uses Ollama with the LLaMA 3 model for offline inference.

Benefits:

No API cost

No internet dependency

Fully local processing

Privacy-preserving

This makes the system deployable in offline environments.