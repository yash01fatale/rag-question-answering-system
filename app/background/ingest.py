# app/background/ingest.py

import os
from app.services.embedder import embed_texts
from app.services.doc_store import add_embeddings
from app.utils.chunker import chunk_text
from app.utils.extractor import extract_text
from app.utils.logger import get_logger

logger = get_logger(__name__)


def ingest_document(file_path: str, filename: str):
    """
    Full document ingestion pipeline:
    1. Extract text from file
    2. Chunk text
    3. Generate embeddings
    4. Store embeddings + metadata
    """

    logger.info("========== INGESTION STARTED ==========")
    logger.info(f"File path   : {file_path}")
    logger.info(f"File name   : {filename}")

    # 1️⃣ Validate file
    if not os.path.exists(file_path):
        logger.error("File does not exist")
        raise FileNotFoundError(f"File not found: {file_path}")

    # 2️⃣ Extract text
    logger.info("Extracting text from document...")
    text = extract_text(file_path)

    if not text or not text.strip():
        logger.error("No text extracted from document")
        raise ValueError("Extracted text is empty")

    logger.info(f"Text extracted successfully (length={len(text)})")

    # 3️⃣ Chunk text
    logger.info("Chunking text...")
    chunks = chunk_text(text)

    if not chunks:
        logger.error("Chunking failed, no chunks created")
        raise ValueError("Chunking produced no output")

    logger.info(f"Created {len(chunks)} chunks")

    # 4️⃣ Generate embeddings
    logger.info("Generating embeddings...")
    embeddings = embed_texts(chunks)

    if embeddings is None or len(embeddings) == 0:
        logger.error("Embedding generation failed")
        raise ValueError("Embeddings are empty")

    logger.info(f"Generated {len(embeddings)} embeddings")

    # 5️⃣ Store in vector database
    logger.info("Storing embeddings in vector store...")
    add_embeddings(
        embeddings=embeddings,
        texts=chunks,
        source=filename
    )

    logger.info("Document successfully ingested")
    logger.info("=========== INGESTION DONE ===========")
