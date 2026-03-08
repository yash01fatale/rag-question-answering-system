from fastapi import APIRouter, UploadFile, File, BackgroundTasks
from pydantic import BaseModel
import os

from app.background.ingest import ingest_document
from app.services.doc_store import (
    get_documents,
    clear_documents
)
from app.services.retriever import retrieve
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)


# -----------------------------
# Request Models
# -----------------------------
class AskRequest(BaseModel):
    question: str


# -----------------------------
# Upload Document
# -----------------------------
@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    background_tasks: BackgroundTasks = None
):
    file_path = os.path.join(DATA_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    logger.info(f"File uploaded: {file.filename}")

    background_tasks.add_task(
        ingest_document,
        file_path=file_path,
        filename=file.filename
    )

    return {"message": "Upload successful"}


# -----------------------------
# Ask Question (FIXED)
# -----------------------------
@router.post("/ask")
def ask(question: str):
    logger.info(f"Question received: {question}")

    chunks = retrieve(question)

    if not chunks:
        return {
            "answer": "I could not find this information in the uploaded document."
        }

    # SIMPLE extractive answer (stable)
    answer = " ".join(chunks[:2])

    return {"answer": answer}

# -----------------------------
# Documents
# -----------------------------
@router.get("/documents")
def list_documents():
    return {"documents": get_documents()}


@router.delete("/documents")
def delete_documents():
    clear_documents()
    return {"message": "All documents cleared"}
