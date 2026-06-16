from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,       # ~800 chars per chunk ≈ 200 tokens
    chunk_overlap=100,    # 100 char overlap to preserve context
    separators=["\n\n", "\n", ". ", " ", ""]  # priority order
)

def chunk_text(text: str) -> List[str]:
    """Split text into overlapping chunks."""
    chunks = splitter.split_text(text)
    # Filter out very short/empty chunks
    return [c.strip() for c in chunks if len(c.strip()) > 50]