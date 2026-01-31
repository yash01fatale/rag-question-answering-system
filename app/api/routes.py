from fastapi import APIRouter, UploadFile, BackgroundTasks, Request
from app.background.ingest import ingest_document
from app.services.retriever import retrieve
from app.services.llm import generate_answer
from slowapi import Limiter
from slowapi.util import get_remote_address
import shutil
from fastapi import Request
from app.services.doc_store import get_documents, clear_documents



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
    
    try:
        answer = generate_answer(context, question)
        return {"answer": answer, "chunks_used": len(chunks)}
    except Exception as e:
        return {"error": str(e)}
    

    return {
        "answer": answer,
        "chunks_used": len(chunks)
    }

@router.get("/documents")
async def list_docs():
    return {"documents": get_documents()}

@router.delete("/documents")
async def delete_docs():
    clear_documents()
    return {"status": "cleared"}
