"""
Thin persistence layer for conversations/messages in Neon Postgres.
Kept separate from rag_pipeline.py so the vector store and chat-history
concerns don't tangle.
"""

import os
import uuid
from contextlib import contextmanager

import psycopg
from dotenv import load_dotenv

load_dotenv()

NEON_DATABASE_URL = os.getenv("NEON_DATABASE_URL", "")


@contextmanager
def get_conn():
    conn = psycopg.connect(NEON_DATABASE_URL)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def create_conversation(user_id: str | None, title: str | None = None) -> str:
    conv_id = str(uuid.uuid4())
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO conversations (id, user_id, title) VALUES (%s, %s, %s)",
            (conv_id, user_id, title),
        )
    return conv_id


def save_message(conversation_id: str, role: str, content: str, sources: list[dict] | None = None):
    import json

    with get_conn() as conn:
        conn.execute(
            "INSERT INTO messages (conversation_id, role, content, sources) "
            "VALUES (%s, %s, %s, %s)",
            (conversation_id, role, content, json.dumps(sources or [])),
        )


def get_history(conversation_id: str) -> list[dict]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT role, content FROM messages WHERE conversation_id = %s ORDER BY created_at",
            (conversation_id,),
        ).fetchall()
    return [{"role": r[0], "content": r[1]} for r in rows]
