import faiss
import numpy as np
import os
import pickle

INDEX_FILE = "data/faiss.index"
DOC_FILE = "data/docs.pkl"

dimension = 384

if os.path.exists(INDEX_FILE):
    index = faiss.read_index(INDEX_FILE)
    documents = pickle.load(open(DOC_FILE, "rb"))
else:
    index = faiss.IndexFlatL2(dimension)
    documents = []

def save():
    faiss.write_index(index, INDEX_FILE)
    pickle.dump(documents, open(DOC_FILE, "wb"))

def add_embeddings(embeddings, chunks):
    global documents
    index.add(np.array(embeddings))
    documents.extend(chunks)
    save()

def search(query_embedding, k=3):
    if len(documents) == 0:
        return []

    D, I = index.search(np.array([query_embedding]), k)
    return [documents[i] for i in I[0]]
