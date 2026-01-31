from app.services.embedder import embed_query
from app.vector_store.faiss_store import search
import time, logging

logger = logging.getLogger(__name__)

def retrieve(query: str):
    start = time.time()

    query_embedding = embed_query(query)
    results = search(query_embedding)

    latency = time.time() - start
    logger.info(f"Retrieval latency: {latency:.3f}s")

    return results
