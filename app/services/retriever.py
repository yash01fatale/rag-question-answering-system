from app.services.embedder import embed_query
from app.vector_store.faiss_store import search
from app.utils.logger import get_logger

logger = get_logger(__name__)


def retrieve(query: str, top_k= 3):
    logger.info("Retrieval started")
    logger.info(f"Query: {query}")

    if not query or not query.strip():
        logger.warning("Empty query")
        return []

    query_embedding = embed_query(query)

    if query_embedding is None:
        logger.error("Query embedding failed")
        return []

    try:
        results = search_similar(query_embedding, top_k=3)
    except Exception as e:
        logger.exception("Vector search failed")
        return []

    if not results:
        logger.warning("No chunks retrieved")
        return []

    logger.info(f"Retrieved {len(results)} chunks")
    return [r["text"] for r in results]