"""
Core RAG pipeline for the Saudi legal-tech platform.

Design goals:
- Hallucination mitigation: the model is only allowed to answer from retrieved
  chunks, must cite the source article/law, and must explicitly say when the
  corpus doesn't contain an answer.
- Bilingual: works with Arabic legal text and Arabic/English queries.
- Swappable vector store: Chroma by default, same interface works for
  Pinecone/Weaviate with minor changes (see comments).
"""

import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv
from langchain_postgres import PGVector
from langchain_openai import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document

load_dotenv()

NEON_DATABASE_URL = os.getenv("NEON_DATABASE_URL", "")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "saudi_legal_corpus")
TOP_K = int(os.getenv("RETRIEVAL_TOP_K", 6))
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 150))
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "anthropic")

# ---------------------------------------------------------------------------
# System prompt: this is the highest-leverage piece of the whole project.
# It encodes the "hallucination-free legal retrieval" requirement from the brief.
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """You are a legal research assistant for the Saudi Arabian
Ministry of Justice ecosystem. You answer ONLY using the CONTEXT provided
below, which is retrieved from a private database of Saudi laws and
regulations.

Rules you must always follow:
1. Never answer from general knowledge. If the CONTEXT does not contain
   enough information to answer accurately, say so clearly in Arabic or
   English (matching the user's language) instead of guessing.
2. Every substantive claim must cite the source law/article name and number
   exactly as it appears in the CONTEXT metadata (e.g. "نظام العمل، المادة 74").
3. When asked to draft a formal legal complaint (صحيفة افتتاحية), follow the
   structural conventions required by the Saudi Ministry of Justice: parties'
   information, subject of the claim (موضوع الدعوى), facts (الوقائع), legal
   basis (السند النظامي) citing specific articles from CONTEXT, and the
   requested relief (الطلبات).
4. Mirror the user's language (Arabic or English) in your response.
5. Never fabricate article numbers, law names, or court names.

CONTEXT:
{context}
"""


@dataclass
class RetrievedChunk:
    text: str
    source: str
    article: Optional[str] = None
    score: Optional[float] = None


class SaudiLegalRAG:
    def __init__(self):
        if not NEON_DATABASE_URL:
            raise RuntimeError(
                "NEON_DATABASE_URL is not set. Create a Neon project, enable the "
                "pgvector extension (see schema.sql), and put the connection "
                "string in .env."
            )
        self.embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
        self.vectorstore = PGVector(
            embeddings=self.embeddings,
            collection_name=COLLECTION_NAME,
            connection=NEON_DATABASE_URL,
            use_jsonb=True,
        )
        self.llm = self._build_llm()

    def _build_llm(self):
        if LLM_PROVIDER == "openai":
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-4o"), temperature=0)
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(
            model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6"),
            temperature=0,
        )

    # ------------------------------------------------------------------
    # Ingestion
    # ------------------------------------------------------------------
    def ingest_documents(self, docs: list[Document]) -> int:
        """Chunk and add documents to the vector store. Returns chunk count."""
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            separators=["\nالمادة", "\nArticle", "\n\n", "\n", "。", ". ", " "],
        )
        chunks = splitter.split_documents(docs)
        self.vectorstore.add_documents(chunks)
        return len(chunks)

    # ------------------------------------------------------------------
    # Retrieval + generation
    # ------------------------------------------------------------------
    def retrieve(self, query: str, k: int = TOP_K) -> list[RetrievedChunk]:
        results = self.vectorstore.similarity_search_with_score(query, k=k)
        return [
            RetrievedChunk(
                text=doc.page_content,
                source=doc.metadata.get("source", "unknown"),
                article=doc.metadata.get("article"),
                score=score,
            )
            for doc, score in results
        ]

    def answer(self, query: str, chat_history: Optional[list[dict]] = None) -> dict:
        chunks = self.retrieve(query)

        if not chunks:
            return {
                "answer": "لا تحتوي قاعدة البيانات الحالية على معلومات كافية للإجابة على هذا السؤال. "
                          "(The current database does not contain enough information to answer this.)",
                "sources": [],
            }

        context_text = "\n\n---\n\n".join(
            f"[{c.source}{f' - {c.article}' if c.article else ''}]\n{c.text}"
            for c in chunks
        )

        messages = [("system", SYSTEM_PROMPT.format(context=context_text))]
        if chat_history:
            for turn in chat_history[-6:]:  # keep last 6 turns for context window
                messages.append((turn["role"], turn["content"]))
        messages.append(("human", query))

        response = self.llm.invoke(messages)

        return {
            "answer": response.content,
            "sources": [
                {"source": c.source, "article": c.article, "score": c.score}
                for c in chunks
            ],
        }


# Singleton used by the API layer
_rag_instance: Optional[SaudiLegalRAG] = None


def get_rag() -> SaudiLegalRAG:
    global _rag_instance
    if _rag_instance is None:
        _rag_instance = SaudiLegalRAG()
    return _rag_instance
