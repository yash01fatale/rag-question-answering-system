from openai import embeddings
from app.utils.chunker import chunk_text
from app.services.embedding import embed_texts
from app.vector_store.faiss_store import add_embeddings
from PyPDF2 import PdfReader
from app.services.doc_store import add_document


def read_file(file_path):
    if file_path.endswith(".txt"):
        return open(file_path).read()

    if file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

def ingest_document(file_path):
    text = read_file(file_path)
    chunks = chunk_text(text)
    embeddings = embed_texts(chunks)
    add_embeddings(embeddings, chunks, file_path)
    add_document(file_path) 