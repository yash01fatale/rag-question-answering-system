# app/api/routes.py

from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
from pydantic import BaseModel
import os
import shutil

from app.background.ingest import ingest_document
from app.services.retriever import retrieve
from app.services.doc_store import (
    get_documents,
    clear_documents,
)
from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)

# =========================
# GLOBAL INGEST STATUS
# =========================
INGEST_STATUS = {
    "state": "idle",          # idle | processing
    "current_file": None,
    "step": None,
}


# =========================
# REQUEST MODELS
# =========================
class AskRequest(BaseModel):
    question: str


# =========================
# STATUS ENDPOINT
# =========================
@router.get("/status")
def get_status():
    """
    Polled by frontend every second
    """
    return INGEST_STATUS


# =========================
# DOCUMENT LIST
# =========================
@router.get("/documents")
def list_documents():
    return {"documents": get_documents()}


@router.delete("/documents")
def delete_documents():
    clear_documents()
    logger.info("All documents cleared")
    return {"message": "Documents cleared"}


# =========================
# FILE UPLOAD
# =========================
@router.post("/upload")
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")

    os.makedirs("data", exist_ok=True)
    file_path = os.path.join("data", file.filename)

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    logger.info(f"File uploaded: {file.filename}")

    # Update status
    INGEST_STATUS["state"] = "processing"
    INGEST_STATUS["current_file"] = file.filename
    INGEST_STATUS["step"] = "Starting ingestion"

    # Run ingestion in background
    background_tasks.add_task(
        _run_ingestion,
        file_path,
        file.filename,
    )

    return {"message": "File uploaded successfully"}


def _run_ingestion(file_path: str, filename: str):
    """
    Wrapper to safely update status during ingestion
    """
    try:
        INGEST_STATUS["step"] = "Extracting text"
        ingest_document(file_path, filename)

        INGEST_STATUS["step"] = "Completed"
        logger.info(f"Ingestion finished: {filename}")

    except Exception as e:
        logger.exception("Ingestion failed")
        INGEST_STATUS["step"] = f"Error: {str(e)}"

    finally:
        INGEST_STATUS["state"] = "idle"
        INGEST_STATUS["current_file"] = None


# =========================
# ASK QUESTION (FIXED)
# =========================
@router.post("/ask")
def ask_question(req: AskRequest):
    """
    IMPORTANT:
    - Expects JSON body { "question": "..." }
    - UI MUST NOT send query params
    """

    question = req.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question is empty")

    logger.info(f"Question received: {question}")

    try:
        chunks = retrieve(question)

        if not chunks:
            return {
                "answer": "No relevant information found in the document."
            }

        # Simple RAG response (can improve later)
        answer = "\n".join(chunks[:3])

        return {"answer": answer}

    except Exception as e:
        logger.exception("Error answering question")
        raise HTTPException(status_code=500, detail="Failed to generate answer")
