
from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


# Embedding Model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# ChromaDB Location
DB_PATH = Path(__file__).resolve().parent / "chroma_db"


# Load Vector Database
vector_db = Chroma(
    collection_name="kaamnow_knowledge",
    persist_directory=str(DB_PATH),
    embedding_function=embeddings
)


# Create Retriever
retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)


# Test Retriever
if __name__ == "__main__":

    question = "How can a customer book a painter?"

    results = retriever.invoke(question)

    print("\nUser Question:", question)
    print("\nRelevant Information:\n")

    for doc in results:
        print("-", doc.page_content)
        print("Category:", doc.metadata.get("category"))
        print()
