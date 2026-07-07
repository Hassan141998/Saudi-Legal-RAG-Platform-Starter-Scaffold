# Saudi Legal RAG Platform — Starter Scaffold

A working starting point for the Upwork job: a RAG backend over Saudi legal
texts + a native RTL Arabic chat frontend.

## Structure
```
backend/    FastAPI + LangChain + Neon (Postgres/pgvector) RAG API
frontend/   Next.js 14 + Tailwind, RTL-first chat UI, original geometric brand mark
DELIVERY_GUIDE.md   How to propose, scope, and hand this off to the client
DEPLOY.md           Step-by-step: Neon setup + Vercel (and backend hosting options)
GITHUB_SETUP.md      Step-by-step: pushing this repo to GitHub
```

## Quickstart

**Windows users: use the `.ps1` scripts below instead of copy-pasting
commands.** Pasting multi-line command blocks into PowerShell is what caused
the `&&` parse errors and wrong-directory mistakes in earlier troubleshooting
— running a script file sidesteps that entirely.

### Backend
```powershell
cd backend
powershell -ExecutionPolicy Bypass -File setup.ps1
```
Then open `backend\.env` and fill in your real `OPENAI_API_KEY`,
`ANTHROPIC_API_KEY`, and `NEON_DATABASE_URL`. Run `schema.sql` against Neon
once (see `DEPLOY.md`), then:
```powershell
.\venv\Scripts\python.exe ingest.py --folder .\data\laws
powershell -ExecutionPolicy Bypass -File run.ps1
```
Leave this terminal window open — it's your live server. Test it worked by
opening http://127.0.0.1:8000/health in a browser; you should see `{"status":"ok"}`.

**macOS/Linux**, same idea without the scripts:
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
psql "$NEON_DATABASE_URL" -f schema.sql
python ingest.py --folder ./data/laws
uvicorn main:app --reload --port 8000
```

### Frontend
**Open a second terminal window** — the frontend runs alongside the backend,
not instead of it.
```powershell
cd frontend
powershell -ExecutionPolicy Bypass -File setup.ps1
```
Open `frontend\.env.local` and confirm `NEXT_PUBLIC_API_URL=http://127.0.0.1:8000`
matches your running backend, then:
```powershell
powershell -ExecutionPolicy Bypass -File run.ps1
```

**macOS/Linux:**
```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

Open http://localhost:3000 — the UI is RTL by default (`dir="rtl"` on `<html>`),
uses an Arabic web font, and the sidebar/chat bubbles mirror correctly using
CSS logical properties instead of hardcoded left/right.

## Why this architecture
- **Hallucination mitigation**: the system prompt in `rag_pipeline.py` forces
  the model to answer only from retrieved chunks and cite law/article names,
  and to say explicitly when the corpus lacks an answer.
- **Neon (Postgres + pgvector) as the vector store**: one database serves
  both embeddings and chat history, and it works cleanly with serverless
  hosting (Vercel) since Neon handles pooled connections. Swapping to
  Pinecone/Weaviate later only touches `rag_pipeline.py`'s constructor.
- **RTL correctness**: layout uses logical CSS properties (`padding-inline-start`,
  `border-start-start-radius`) so the same classes work correctly whether
  `dir` is `rtl` or `ltr` — no mirrored duplicate stylesheets needed.
- **Legal complaint drafting**: prompt explicitly encodes the Ministry of
  Justice's صحيفة افتتاحية structure (parties, subject, facts, legal basis, relief).

## Visual identity
A charcoal + brass + deep-emerald palette (not the default warm-cream AI
look) with one signature element: an original eight-point star tessellation
(`frontend/public/pattern-star.svg`), a classic khatam/Islamic-geometric
construction, used once as a quiet header pattern and again, larger, in the
logo mark (`frontend/components/Logo.tsx`). Everything else — bubbles, inputs,
sidebar — stays quiet so that one pattern reads as intentional, not decorative
noise.

## Next steps to turn this into the real deliverable
1. Replace the sample ingestion with the client's actual private legal corpus.
2. Add auth (Supabase) so each firm/user only sees their own chat history.
3. Add streaming responses (SSE) for a snappier chat feel.
4. Add a review/audit log for every generated legal complaint (compliance).
5. Load-test retrieval quality with a set of real Saudi legal Q&A pairs.
