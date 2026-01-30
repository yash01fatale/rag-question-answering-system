from fastapi import APIRouter, UploadFile, BackgroundTasks, Request
from app.background.ingest import ingest_document
from app.services.retriever import retrieve
from app.services.llm import generate_answer
from slowapi import Limiter
from slowapi.util import get_remote_address
import shutil
from fastapi import Request


router = APIRouter()

limiter = Limiter(key_func=get_remote_address)

@router.post("/upload")
@limiter.limit("5/minute")
async def upload_doc(request: Request, file: UploadFile, bg: BackgroundTasks):
    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    bg.add_task(ingest_document, file_path)

    return {"status": "ingestion started"}

@router.post("/ask")
@limiter.limit("20/minute")
async def ask_question(request: Request, question: str):
    chunks = retrieve(question)
    context = "\n".join(chunks)
    answer = generate_answer(context, question)
    return {"answer": answer}
