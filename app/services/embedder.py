from sentence_transformers import SentenceTransformer

# load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_chunks(chunks):
    return model.encode(chunks)

def embed_query(query: str):
    return model.encode(query)
