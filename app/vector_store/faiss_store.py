import faiss
import numpy as np
from app.utils.logger import get_logger

logger = get_logger(__name__)

# GLOBAL STATE (VERY IMPORTANT)
index = None
documents = []


def add_embeddings(embeddings, texts, source):
    global index, documents

    vectors = np.array(embeddings).astype("float32")

    if index is None:
        dim = vectors.shape[1]
        index = faiss.IndexFlatL2(dim)
        logger.info(f"FAISS index created (dim={dim})")

    index.add(vectors)

    for text in texts:
        documents.append({
            "text": text,
            "source": source
        })

    logger.info(f"Stored {len(texts)} chunks for document: {source}")


def search(query_embedding, top_k=5):
    global index, documents

    if index is None or len(documents) == 0:
        logger.warning("Vector store empty")
        return []

    query_vector = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query_vector, top_k)

    results = []
    for idx in indices[0]:
        if idx < len(documents):
            results.append(documents[idx]["text"])

    return results
