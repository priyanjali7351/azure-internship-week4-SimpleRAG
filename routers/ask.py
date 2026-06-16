from fastapi import APIRouter
from pydantic import BaseModel
from services.embedder import get_embedding
from services.vector_store import search_similar
from services.answerer import generate_answer

router = APIRouter()

class QuestionRequest(BaseModel):
    question: str
    top_k: int = 3  # how many chunks to retrieve

@router.post("/ask")
async def ask_question(body: QuestionRequest):
    # Step 1: Embed the user's question
    query_vec = get_embedding(body.question)

    # Step 2: Retrieve top-k relevant chunks
    chunks = search_similar(query_vec, top_k=body.top_k)

    # Step 3: Generate a grounded answer
    answer = generate_answer(body.question, chunks)

    return {
        "question": body.question,
        "answer": answer,
        "retrieved_chunks": chunks,
        "num_chunks_used": len(chunks)
    }