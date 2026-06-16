import chromadb
from chromadb.config import Settings
from typing import List
import uuid

# Persistent storage — data survives restarts
chroma_client = chromadb.PersistentClient(path="./chroma_db")

# Get or create a collection (like a table)
collection = chroma_client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"}  # use cosine similarity
)

def store_chunks(chunks: List[str], embeddings: List[List[float]], source: str):
    """Store text chunks with their embeddings in ChromaDB."""
    ids = [str(uuid.uuid4()) for _ in chunks]
    metadatas = [{"source": source, "chunk_index": i} for i, _ in enumerate(chunks)]

    collection.add(
        ids=ids,
        documents=chunks,       # raw text (for returning to LLM)
        embeddings=embeddings,  # vectors (for similarity search)
        metadatas=metadatas     # extra info (source file, index)
    )

def search_similar(query_embedding: List[float], top_k: int = 3) -> List[str]:
    """Find top-k most similar chunks to a query vector."""
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )
    return results["documents"][0]  # list of chunk texts