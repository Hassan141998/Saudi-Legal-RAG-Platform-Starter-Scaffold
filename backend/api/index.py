"""
Entrypoint for deploying the FastAPI backend as Vercel serverless functions.
Vercel's @vercel/python runtime looks for an ASGI `app` object here.

Note: cold starts will be slower than a always-on host like Railway/Render
because LangChain + the embeddings/LLM clients get re-imported on cold start.
For a production legal-tech workload with real traffic, Railway/Render/Fly is
the more predictable choice — see ../../DEPLOY.md for both options.
"""

import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from main import app  # noqa: E402,F401
