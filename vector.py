from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
# from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
import os
import pandas as pd

# Load CSV
df = pd.read_csv("realistic_restaurant_reviews.csv")
print("CSV Columns:", df.columns)  # Debugging step

# Embeddings + DB setup
embeddings = OllamaEmbeddings(model="mxbai-embed-large")
db_location = "./chroma_langchain_db"
add_documents = not os.path.exists(db_location)

# Build documents
documents = []
ids = []
if add_documents:
    for i, row in df.iterrows():
        doc = Document(
            page_content=str(row.get("Title", "")) + " " + str(row.get("Review", "")),
            metadata={"ratings": row.get("Rating", None), "date": row.get("Date", None)}
        )
        documents.append(doc)
        ids.append(str(i))

# Initialize Chroma
vector_store = Chroma(
    collection_name="restaurant_reviews",
    persist_directory=db_location,
    embedding_function=embeddings
)

# Add documents if first run
if add_documents:
    vector_store.add_documents(documents=documents, ids=ids)

# Create retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 5})
