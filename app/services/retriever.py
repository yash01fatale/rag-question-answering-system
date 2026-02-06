# app/services/retriever.py

from app.services.embedder import embed_query
from app.vector_store.faiss_store import search
from app.utils.logger import get_logger

logger = get_logger(__name__)


def retrieve(query: str, top_k: int = 3):
    logger.info("Retrieval started")
    logger.info(f"Query: {query}")

    query_embedding = embed_query(query)
    results = search(query_embedding, top_k)

    logger.info(f"Retrieved {len(results)} chunks")
    return results
