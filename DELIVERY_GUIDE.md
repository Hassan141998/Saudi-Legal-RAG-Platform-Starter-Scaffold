# How to Deliver This Project to the Client

## 1. Before you propose
- Note the client's account is unverified payment + 0% hire rate on their only job. Mitigate risk: ask for **milestone-based payment** or **hourly with the Upwork tracker**, not a lump sum upfront.
- Because the job is "< 1 month" and hourly, treat it as a scoped MVP, not the full legal platform — set that expectation in the proposal.

## 2. Proposal (spend your 10 Connects well)
Cover exactly the 3 things they asked for:
1. **RAG experience** — one line on pipelines you've built (chunking strategy, vector DB, hallucination controls).
2. **RTL examples** — link 1-2 Arabic/RTL UI projects, or if none, mention you'll share a live RTL demo (this scaffold) instead of just claiming skill.
3. **Availability + team structure** — say clearly whether you're solo full-stack or a 2-person team, and your weekly hours.

Keep it under ~150 words. Attach or link a working demo — a live link converts far better than a text pitch for AI/RAG jobs.

## 3. Suggested milestones
| Milestone | Deliverable | Typical share of budget |
|---|---|---|
| 1 | RAG backend live: ingest sample laws, `/chat` endpoint answering with citations | 30% |
| 2 | RTL frontend connected to backend, chat + complaint-drafting flow working | 30% |
| 3 | Security pass (auth, encrypted storage, rate limiting) + deployed to staging | 20% |
| 4 | Client UAT, revisions, production deploy, handover docs | 20% |

Get client sign-off (a short Loom or message) at the end of each milestone before starting the next — this protects you given their unverified payment status.

## 4. What to actually hand over
- **Code**: private GitHub repo, client added as collaborator (don't zip-and-email).
- **Deployment**: frontend on Vercel, backend on Railway/Render/Fly.io (or their own AWS if they have Saudi data-residency requirements — confirm this, it matters for legal data).
- **Environment docs**: a filled-in `.env.example` explanation (never commit real keys).
- **A 5-10 min Loom walkthrough** in Arabic or English showing: asking a legal question, seeing a cited answer, drafting a سحيفة افتتاحية.
- **A short README** covering how to re-ingest new laws when regulations update (`ingest.py --folder ...`).

## 5. Data residency & compliance note (important for this client)
Saudi legal data may fall under NDMO / SDAIA data regulations. Before going to production, flag to the client explicitly:
- Where the vector DB and documents will be hosted (ideally KSA-region or at minimum confirm client's approval).
- That you're not providing legal advice — outputs should carry a disclaimer that a licensed Saudi lawyer must review anything filed with the Ministry of Justice.
This protects you contractually and shows domain awareness, which the posting explicitly values.

## 6. Fast way to demo credibility in the proposal
Spin up this scaffold, ingest 2-3 real (public) Saudi regulations (e.g. Labor Law articles), deploy the frontend to Vercel, and paste that live URL in your proposal. For a job with 20-50 competing proposals, a working link beats every paragraph of claimed experience.
