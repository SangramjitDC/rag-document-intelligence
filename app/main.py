from fastapi import FastAPI, UploadFile, File
from dotenv import load_dotenv

from app.rag.ingest import ingest_file
from app.rag.query import answer_question

load_dotenv()

app = FastAPI(title="RAG Document Intelligence API", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ingest")
async def ingest(document: UploadFile = File(...)):
    return await ingest_file(document)


@app.post("/ask")
async def ask(payload: dict):
    question = payload.get("question", "")
    k = int(payload.get("k", 4))
    return await answer_question(question, k)