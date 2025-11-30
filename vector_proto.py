from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import pandas as pd
import os

# ============================
# Load your restaurant reviews
# ============================
df = pd.read_csv("indian_restuarant.csv")   # <-- change filename if needed

# Use a strong embedding model (recommended)
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

# Vector DB directory
db_location = "./chrome_langchain_db"

# Add docs only if database does not exist
add_documents = not os.path.exists(db_location)

# ============================
# Prepare documents
# ============================
if add_documents:
    documents = []
    ids = []

    for i, row in df.iterrows():
        # Combine review text cleanly
        content = (
            f"Title: {row['Title']}\n"
            f"Date: {row['Date']}\n"
            f"Rating: {row['Rating']}\n"
            f"Review: {row['Review']}"
        )

        # Create Document object
        doc = Document(
            page_content=content,
            metadata={
                "title": row["Title"],
                "rating": int(row["Rating"]),
                "date": row["Date"],
            },
        )

        documents.append(doc)
        ids.append(str(i))

# ============================
# Create / Load Vector Store
# ============================
vector_store = Chroma(
    collection_name="indian_restaurant_reviews",
    persist_directory=db_location,
    embedding_function=embeddings
)

# ============================
# Add Documents Only Once
# ============================
if add_documents:
    print("Adding documents to Chroma DB...")
    vector_store.add_documents(documents=documents, ids=ids)
    print("Documents stored successfully!")

# ============================
# Retriever
# ============================
retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}  # return top 5 most relevant reviews
)

print("Vector store ready!")
