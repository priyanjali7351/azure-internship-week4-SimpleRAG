from openai import AzureOpenAI
from typing import List
import os

client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2024-02-01"
)

CHAT_MODEL = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")

def generate_answer(question: str, chunks: List[str]) -> str:
    """Generate a grounded answer using retrieved context."""

    # Build context block from retrieved chunks
    context = "\n\n---\n\n".join(chunks)

    system_prompt = """You are a document assistant. 
Answer the user's question using ONLY the context provided below.
If the answer is not in the context, say: "I couldn't find this in the provided documents."
Do not use any external knowledge. Be concise and accurate."""

    user_message = f"""CONTEXT:
{context}

QUESTION: {question}

ANSWER:"""

    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        max_tokens=500,
        temperature=0.1  # low temp = factual, not creative
    )

    return response.choices[0].message.content.strip()