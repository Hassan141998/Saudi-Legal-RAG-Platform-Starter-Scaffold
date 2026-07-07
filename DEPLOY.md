# Deploying: Vercel + Neon

## 1. Set up Neon first (the database both halves depend on)
1. Create a project at https://console.neon.tech.
2. Open the **SQL Editor** for that project and run the contents of
   `backend/schema.sql` (enables `pgvector`, creates `conversations` /
   `messages` tables — `langchain-postgres` creates its own embedding tables
   automatically the first time you ingest documents).
3. Copy the **pooled connection string** Neon gives you (it looks like
   `postgresql://user:pass@ep-xxxx-pooler.region.aws.neon.tech/dbname?sslmode=require`)
   — use the *pooled* one, not the direct one, for serverless hosting.
4. Put it in `backend/.env` as `NEON_DATABASE_URL`.

## 2. Ingest your legal corpus into Neon
```bash
cd backend
pip install -r requirements.txt
python ingest.py --folder ./data/laws
```
This chunks your documents and writes embeddings straight into Neon via
pgvector — no separate vector DB service needed.

## 3. Deploy the frontend to Vercel
```bash
cd frontend
npm i -g vercel   # if you don't have it already
vercel login
vercel
```
When prompted:
- Set the project root to `frontend/` if deploying from the repo root.
- Add environment variables in the Vercel dashboard (Project → Settings →
  Environment Variables):
  - `NEXT_PUBLIC_API_URL` → your backend's public URL (see step 4)
  - `NEXT_PUBLIC_API_KEY` → matches `API_SECRET_KEY` in the backend `.env`

Then `vercel --prod` to promote to production. You'll get a `*.vercel.app`
URL immediately — good for sharing a live demo link in a proposal or with
the client for UAT.

## 4. Deploy the backend — two supported paths

### Path A: also on Vercel (fastest to set up)
The scaffold includes `backend/vercel.json` and `backend/api/index.py` so
you can `vercel` deploy the backend the same way as the frontend. Good for
demos and light traffic.
**Trade-off to flag to the client:** Vercel's Python functions cold-start
and have request time limits, which matters once documents/queries get
larger. Fine for an MVP; not what you'd pick for sustained production load.

### Path B: Railway / Render / Fly.io (recommended for production)
These give you an always-on process, which suits a RAG pipeline making
LLM calls that can occasionally run long.
```bash
# Railway example
railway init
railway up
railway variables set NEON_DATABASE_URL=... OPENAI_API_KEY=... ANTHROPIC_API_KEY=... API_SECRET_KEY=...
```
Point `NEXT_PUBLIC_API_URL` in the Vercel frontend at whatever domain
Railway/Render assigns.

## 5. Data residency note
Neon's default regions are US/EU/Asia-Pacific AWS regions — there is
currently no Saudi-based region. If the client has a strict KSA data
residency requirement for legal data, confirm this is acceptable to them
in writing before going to production, or plan for a regional Postgres
instance instead (e.g. an AWS RDS instance in `me-south-1` Bahrain, which
is pgvector-compatible).

## 6. Smoke test after deploying
```bash
curl -X POST https://<your-backend-domain>/chat \
  -H "Content-Type: application/json" \
  -H "x-api-key: <API_SECRET_KEY>" \
  -d '{"query": "ما هي مدة الإجازة السنوية في نظام العمل السعودي؟"}'
```
You should get back an answer with a `sources` array citing the ingested
law/article — if `sources` is empty, re-check that ingestion actually ran
against the same Neon database the backend is pointed at.
