import time
from app.services.embedding import embed_texts
from app.vector_store.faiss_store import search

def retrieve(query):
    start = time.time()

    embedding = embed_texts([query])[0]
    results = search(embedding)

    latency = time.time() - start
    print(f"[METRIC] Retrieval latency: {latency:.3f}s")

    return results
