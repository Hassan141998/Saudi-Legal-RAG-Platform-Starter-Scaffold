import os

from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag_pipeline import get_rag
from db import create_conversation, save_message, get_history

load_dotenv()

app = FastAPI(title="Saudi Legal RAG API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten to your frontend domain in production
    allow_methods=["*"],
    allow_headers=["*"],
)

API_SECRET_KEY = os.getenv("API_SECRET_KEY", "change-me-in-production")


class ChatTurn(BaseModel):
    role: str  # "human" or "ai"
    content: str


class ChatRequest(BaseModel):
    query: str
    chat_history: list[ChatTurn] = []
    conversation_id: str | None = None  # omit to start a new conversation
    user_id: str | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[dict]
    conversation_id: str


def verify_key(x_api_key: str | None):
    if x_api_key != API_SECRET_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")


@app.get("/")
def root():
    return {
        "service": "Saudi Legal RAG API",
        "status": "running",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, x_api_key: str | None = Header(default=None)):
    verify_key(x_api_key)
    rag = get_rag()

    conversation_id = req.conversation_id or create_conversation(req.user_id, title=req.query[:60])

    history = [{"role": t.role, "content": t.content} for t in req.chat_history]
    result = rag.answer(req.query, chat_history=history)

    save_message(conversation_id, "human", req.query)
    save_message(conversation_id, "ai", result["answer"], result.get("sources"))

    return {**result, "conversation_id": conversation_id}


@app.get("/conversations/{conversation_id}/messages")
def conversation_messages(conversation_id: str, x_api_key: str | None = Header(default=None)):
    verify_key(x_api_key)
    return {"messages": get_history(conversation_id)}


if __name__ == "__main__":
    # Lets PyCharm's Run button (or `python main.py`) start the server directly,
    # instead of just importing the app and exiting immediately.
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


# Run with: uvicorn main:app --reload --port 8000
