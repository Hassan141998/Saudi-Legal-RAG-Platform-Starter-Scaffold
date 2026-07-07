-- Run this once against your Neon database (Neon SQL Editor, or `psql $NEON_DATABASE_URL -f schema.sql`)

-- 1. Enable pgvector — this is what makes Neon usable as the vector store,
--    so no separate Pinecone/Weaviate service is needed.
CREATE EXTENSION IF NOT EXISTS vector;

-- 2. langchain-postgres (PGVector) creates and manages its own
--    `langchain_pg_collection` / `langchain_pg_embedding` tables automatically
--    on first `add_documents()` call — no manual table needed for that part.

-- 3. Chat history — used by the API to persist conversations per user/session.
CREATE TABLE IF NOT EXISTS conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id TEXT,                       -- pair with your auth provider's user id
    title TEXT,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID REFERENCES conversations(id) ON DELETE CASCADE,
    role TEXT NOT NULL CHECK (role IN ('human', 'ai')),
    content TEXT NOT NULL,
    sources JSONB,                      -- retrieved [{source, article, score}, ...]
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_messages_conversation ON messages(conversation_id);
CREATE INDEX IF NOT EXISTS idx_conversations_user ON conversations(user_id);
