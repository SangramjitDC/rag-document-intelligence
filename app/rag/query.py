from langchain_google_genai import ChatGoogleGenerativeAI
from app.rag.store import get_vectorstore

async def answer_question(question: str, k: int = 4):
    if not question.strip():
        return {"ok": False, "error": "Question is empty"}

    vs = get_vectorstore()
    docs = vs.similarity_search(question, k=k)

    context = "\n\n".join([f"[{i}] {d.page_content}" for i, d in enumerate(docs)])
    sources = [{"source": d.metadata.get("source"), "chunk": d.metadata.get("chunk")} for d in docs]

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.2)

    prompt = f"""
You are a helpful assistant. Answer the question using ONLY the context.
If the answer isn't in the context, say "I don't know".

Context:
{context}

Question:
{question}
"""
    response = llm.invoke(prompt)

    return {"ok": True, "answer": response.content, "sources": sources}