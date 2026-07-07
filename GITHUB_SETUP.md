# Pushing This Project to GitHub

You'll need [Git](https://git-scm.com/) installed, and either the [GitHub CLI](https://cli.github.com/)
(`gh`) or a browser.

## Option A — using GitHub CLI (fastest)
```bash
cd saudi-legal-rag
git init
git add .
git commit -m "Initial commit: Saudi legal RAG platform scaffold"

# Creates the repo on GitHub and pushes in one step
gh repo create saudi-legal-rag --private --source=. --remote=origin --push
```

## Option B — using the GitHub website
```bash
cd saudi-legal-rag
git init
git add .
git commit -m "Initial commit: Saudi legal RAG platform scaffold"
```
1. Go to https://github.com/new, create an empty repo named `saudi-legal-rag` (don't add a README/gitignore there — you already have them).
2. Copy the remote URL it gives you, then:
```bash
git remote add origin https://github.com/<your-username>/saudi-legal-rag.git
git branch -M main
git push -u origin main
```

## If you're delivering this to the client's own GitHub account
Ask the client to create an empty repo and add you as a collaborator
(Settings → Collaborators), or to give you the remote URL — don't ask them
to share account credentials. Then just swap the `origin` URL above for
theirs before pushing.

## Before every push — sanity check
```bash
git status
```
Confirm `.env`, `.env.local`, `node_modules/`, `.next/`, and `chroma_db/` are
**not** listed as staged files — `.gitignore` already excludes them, but it's
worth a glance so no API key ever gets committed.

## Keeping secrets out of GitHub for good
If you ever commit a real key by accident:
```bash
git rm --cached backend/.env
git commit -m "Remove committed secret"
```
Then **rotate that key** immediately (treat it as compromised) — removing
it from a later commit doesn't erase it from git history.
