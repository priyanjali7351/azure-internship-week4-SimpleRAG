from openai import AzureOpenAI
import os
from typing import List
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2024-02-01"
)

CHAT_MODEL = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")

def rewrite_question(question: str, history: List[dict]) -> str:

    recent_history = history[-6:]  # last 3 user-assistant pairs

    history_text = "\n".join(
        f"{msg['role']}: {msg['content']}"
        for msg in recent_history
    )

    prompt = f"""
Given the conversation history and the latest user question,
rewrite the latest question as a standalone question.

Do NOT answer the question.
Do NOT add new information.
Return only the rewritten question.

Conversation:
{history_text}

Latest Question:
{question}
"""
    
    print("\n===== HISTORY =====")
    print(history_text)

    print("\n===== QUESTION =====")
    print(question)

    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": "You rewrite follow-up questions into standalone questions."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()