# Backend (CloudPanel VPS)

FastAPI service + Python worker for Zerodha auto-trading strategy execution.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## Worker

```bash
python app/worker.py
```

## Deploy

Deploy this folder as an independent git repository to your VPS/CloudPanel.
