from services.supabase_client import supabase

def save_message(session_id: str, role: str, content: str):
    supabase.table("chat_history").insert({
        "session_id": session_id,
        "role": role,
        "content": content
    }).execute()


def get_chat_history(session_id: str):
    response = (
        supabase.table("chat_history")
        .select("*")
        .eq("session_id", session_id)
        .order("created_at")
        .execute()
    )

    return response.data