from fastapi import UploadFile
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.rag.store import get_vectorstore

def extract_text_from_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    texts = []
    for page in reader.pages:
        txt = page.extract_text() or ""
        texts.append(txt)
    return "\n".join(texts)

async def ingest_file(document: UploadFile):
    filename = (document.filename or "").lower()
    tmp_path = f"./tmp_{document.filename}"  # Windows-safe temp path

    content = await document.read()
    with open(tmp_path, "wb") as f:
        f.write(content)

    if filename.endswith(".pdf"):
        text = extract_text_from_pdf(tmp_path)
    elif filename.endswith(".txt"):
        text = content.decode("utf-8", errors="ignore")
    else:
        return {"ok": False, "error": "Only PDF or TXT supported"}

    splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=150)
    chunks = splitter.split_text(text)

    metadatas = [{"source": document.filename, "chunk": i} for i in range(len(chunks))]

    vs = get_vectorstore()
    vs.add_texts(chunks, metadatas=metadatas)
    vs.persist()

    return {"ok": True, "filename": document.filename, "chunks_added": len(chunks)}