# app/services/doc_store.py

from app.utils.logger import get_logger

logger = get_logger(__name__)

# In-memory stores
documents = []        # list of document names
chunks_store = []     # list of text chunks
embeddings_store = [] # list of embeddings
sources_store = []    # list of document names per chunk


# =========================
# DOCUMENT MANAGEMENT
# =========================

def add_document(name: str):
    if name not in documents:
        documents.append(name)
        logger.info(f"Document registered: {name}")


def get_documents():
    return documents


def clear_documents():
    documents.clear()
    chunks_store.clear()
    embeddings_store.clear()
    sources_store.clear()
    logger.warning("All documents and embeddings cleared")


def remove_document(name: str):
    global chunks_store, embeddings_store, sources_store

    if name not in documents:
        return

    documents.remove(name)

    # Remove related chunks + embeddings
    filtered = [
        (c, e, s)
        for c, e, s in zip(chunks_store, embeddings_store, sources_store)
        if s != name
    ]

    if filtered:
        chunks_store, embeddings_store, sources_store = map(list, zip(*filtered))
    else:
        chunks_store, embeddings_store, sources_store = [], [], []

    logger.warning(f"Removed document and vectors: {name}")


# =========================
# VECTOR STORE
# =========================

def add_embeddings(embeddings, texts, source):
    """
    Store embeddings + chunks + source mapping
    """

    if len(embeddings) != len(texts):
        raise ValueError("Embeddings and texts length mismatch")

    add_document(source)

    for emb, text in zip(embeddings, texts):
        embeddings_store.append(emb)
        chunks_store.append(text)
        sources_store.append(source)

    logger.info(
        f"Stored {len(texts)} chunks for document: {source}"
    )


def get_vector_data():
    """
    Used by retriever / FAISS
    """
    return embeddings_store, chunks_store, sources_store
