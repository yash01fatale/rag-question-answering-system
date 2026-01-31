import faiss
import numpy as np

# FAISS index
dimension = 384
index = faiss.IndexFlatL2(dimension)

# in-memory doc storage
documents = []

def add_embeddings(embeddings, chunks, source="uploaded"):
    global documents

    vectors = np.array(embeddings).astype("float32")
    index.add(vectors)

    # store structured docs
    for c in chunks:
        documents.append({
            "text": c,
            "source": source
        })


def search(query_embedding, k=3):
    if index.ntotal == 0:
        return []

    query = np.array([query_embedding]).astype("float32")
    D, I = index.search(query, k)

    results = []
    for idx in I[0]:
        if idx < len(documents):
            results.append(documents[idx]["text"])

    return results
