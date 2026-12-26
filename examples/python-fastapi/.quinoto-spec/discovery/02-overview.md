# 02 — Overview

## What it is

Minimal REST API for users (`/users`) used as a QuinotoSpec **playground**: the
`.quinoto-spec/` in this directory is a real and complete example (discovery,
proposal, stories, tasks and changelog) to see the result before investing
time in your own project.

## Stack

Python 3.11+ · FastAPI · pydantic v2 · pytest + httpx (`TestClient`)

## Structure

```text
python-fastapi/
├── .quinoto-spec/                 # QuinotoSpec pipeline (real example)
│   ├── discovery/                 # 8 context files
│   ├── proposals/users-api/       # proposal + stories + tasks (completed)
│   ├── changelog/                 # v2 entry for the only proposal
│   └── prefix-registry.md         # prefix USRS-9k1m
├── app/
│   ├── main.py                    # FastAPI app + routes /
│   ├── models.py                  # User and UserCreate (pydantic)
│   └── routes/users.py            # In-memory user CRUD
├── tests/                         # pytest + TestClient
└── requirements.txt
```

## What it does

- `GET /` and `GET /health` for smoke checks
- `GET /users/`, `POST /users/`, `GET /users/{id}` on an in-memory list
- No database, no authentication: the focus of the example is the QuinotoSpec
  flow, not the infrastructure

## How to start it

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload   # Swagger at http://127.0.0.1:8000/docs
pytest -v
```
