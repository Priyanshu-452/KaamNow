
from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from knowledge_base import documents


# Embedding Model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Vector Database Storage Location
DB_PATH = Path(__file__).resolve().parent / "chroma_db"


# Store Documents in ChromaDB
vector_db = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="kaamnow_knowledge",
    persist_directory=str(DB_PATH)
)


print("ChromaDB Created Successfully!")
print("Total Documents Stored:", len(documents))
print("Database Location:", DB_PATH)
