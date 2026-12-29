
from langchain_huggingface import HuggingFaceEmbeddings

# Load local embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Test sentences
text = "KaamNow provides painter and plumber services."

# Convert text into vector
vector = embeddings.embed_query(text)

print("Embedding Model Loaded Successfully!")

print("Vector Length:", len(vector))

print("First 5 Values:", vector[:5])
