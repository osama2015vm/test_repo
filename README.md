# Log Analyzer Demo (FastAPI)

Minimal demo app to test your log-analysis pipeline. Includes:
- FastAPI service with `/health`, `/analyze`, `/logs`
- Sample JSON logs
- Scripts to create **30 GitHub issues** (via GitHub CLI or REST)

## Quickstart
```bash
# (A) Run locally
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# (B) Initialize git & push to a new GitHub repo
git add .
git commit -m "init: log analyzer demo app"
git push origin main

# (C) Create 30 issues (choose one method)
# gh CLI (recommended)
bash scripts/create_issues_gh.sh osama2015vm test_repo

# REST API script (fallback, requires GITHUB_TOKEN env)
export GITHUB_TOKEN=ghp_...yourtoken...
python scripts/create_issues_rest.py osama2015vm test_repo
```

## Endpoints
- `GET /health` → {"status":"ok"}
- `POST /analyze` → accepts JSON logs, returns mock findings
- `GET /logs/sample` → returns bundled sample logs

## License
MIT