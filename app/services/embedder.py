# app/services/embedder.py

from sentence_transformers import SentenceTransformer

# Load model once (IMPORTANT for performance)
_model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_texts(texts: list[str]) -> list[list[float]]:
    """
    Embed a list of texts (used during ingestion)
    """
    return _model.encode(texts, convert_to_numpy=True).tolist()


def embed_query(query: str) -> list[float]:
    """
    Embed a single query (used during retrieval)
    """
    return _model.encode([query], convert_to_numpy=True)[0].tolist()
