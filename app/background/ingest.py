from app.services.ingestion_status import ingestion_status
from app.utils.chunker import chunk_text
from app.services.embedder import embed_chunks
from app.vector_store.faiss_store import add_embeddings
from app.utils.extractor import extract_text


def ingest_document(file_path: str, filename: str):
    try:
        ingestion_status["state"] = "processing"
        ingestion_status["current_file"] = filename
        ingestion_status["step"] = "Extracting text"

        text = extract_text(file_path)
        if not text:
            ingestion_status["state"] = "error"
            ingestion_status["step"] = "No extractable text"
            return

        ingestion_status["step"] = "Chunking text"
        chunks = chunk_text(text)
        if not chunks:
            ingestion_status["state"] = "error"
            ingestion_status["step"] = "No valid chunks created"
            return

        ingestion_status["step"] = "Generating embeddings"
        embeddings = embed_chunks(chunks)

        ingestion_status["step"] = "Storing vectors"
        add_embeddings(embeddings, chunks)

        ingestion_status["state"] = "ready"
        ingestion_status["step"] = "Document ready for questions"

    except Exception as e:
        ingestion_status["state"] = "error"
        ingestion_status["step"] = f"Error: {str(e)}"
