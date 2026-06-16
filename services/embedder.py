from openai import AzureOpenAI
from services.vector_store import store_chunks
import os
from dotenv import load_dotenv
from typing import List

load_dotenv()

client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2024-02-01"
)

EMBED_MODEL = os.getenv("AZURE_OPENAI_EMBED_DEPLOYMENT", "text-embedding-3-small")

def get_embedding(text: str) -> List[float]:
    """Get embedding vector for a single text."""
    response = client.embeddings.create(
        model=EMBED_MODEL,
        input=text.replace("\n", " ")  # clean newlines
    )
    return response.data[0].embedding

def embed_and_store(chunks: List[str], source: str):
    """Embed all chunks and store in vector DB."""
    embeddings = []
    for chunk in chunks:
        vec = get_embedding(chunk)
        embeddings.append(vec)

    store_chunks(chunks, embeddings, source=source)
    print(f"✅ Stored {len(chunks)} chunks from '{source}'")