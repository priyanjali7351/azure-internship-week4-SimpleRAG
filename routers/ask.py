from fastapi import APIRouter
from pydantic import BaseModel
from services.embedder import get_embedding
from services.vector_store import search_similar
from services.answerer import generate_answer
from services.chat_history import save_message
from services.chat_history import get_chat_history
from services.query_rewriter import rewrite_question


router = APIRouter()

class QuestionRequest(BaseModel):
    session_id: str
    question: str
    top_k: int = 3  # how many chunks to retrieve

@router.post("/ask")
async def ask_question(body: QuestionRequest):

    history = get_chat_history(body.session_id)

    # Step 1: Embed the user's question
    
    rewritten_question = rewrite_question(body.question, history)

    query_vec = get_embedding(rewritten_question)

    # Step 2: Retrieve top-k relevant chunks
    chunks = search_similar(query_vec, top_k=body.top_k)

    # Step 3: Generate a grounded answer
    answer = generate_answer(body.question, chunks)

    save_message(
        body.session_id,
        "user",
        body.question
    )

    save_message(
        body.session_id,
        "assistant",
        answer
    )

    return {
        "question": body.question,
        "answer": answer,
        "retrieved_chunks": chunks,
        "num_chunks_used": len(chunks)
    }