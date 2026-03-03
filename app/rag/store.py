import os
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

def get_vectorstore():
    chroma_dir = os.getenv("CHROMA_DIR", "./chroma_db")
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    return Chroma(
        collection_name="docs",
        persist_directory=chroma_dir,
        embedding_function=embeddings,
    )