from fastapi import APIRouter, UploadFile, File, HTTPException
from services.blob_service import upload_to_blob
from utils.text_extractor import extract_text
from services.chunker import chunk_text
from services.embedder import embed_and_store

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    allowed = ["txt", "pdf", "docx"]
    ext = file.filename.lower().split(".")[-1]
    if ext not in allowed:
        raise HTTPException(400, "Only TXT, PDF, DOCX supported")

    file_bytes = await file.read()

    # Step 1: Upload raw file to Azure Blob
    blob_url = upload_to_blob(file_bytes, file.filename)

    # Step 2: Extract text
    text = extract_text(file_bytes, file.filename)

    # Step 3: Chunk the text
    chunks = chunk_text(text)

    # Step 4: Embed and store in vector DB
    embed_and_store(chunks, source=file.filename)

    return {
        "filename": file.filename,
        "blob_url": blob_url,
        "chunks_created": len(chunks),
        "status": "indexed"
    }