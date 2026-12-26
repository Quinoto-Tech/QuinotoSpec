# Playground: Python FastAPI with QuinotoSpec

Minimal REST API (users) with the QuinotoSpec pipeline **already generated**: this is the
example to clone when you want to see what `.quinoto-spec/` looks like in a real project
before investing time in your own.

## In 5 minutes

```bash
# 1. Start the example (without installing the package)
cd examples/python-fastapi
pip install -r requirements.txt
pytest -v                       # 5 green tests
uvicorn app.main:app --reload   # Swagger at http://127.0.0.1:8000/docs

# 2. Look at the already generated pipeline
cat .quinoto-spec/discovery/01-stack-profile.md
cat .quinoto-spec/proposals/users-api/proposal.md
cat .quinoto-spec/changelog/*.md

# 3. (Optional) Install QuinotoSpec and ask for the next step
cd ../..
./install.sh --opencode
# in the IDE, inside examples/python-fastapi:
@quinotospec.help
```

`@quinotospec.help` reads the existing `.quinoto-spec/` and recommends the next concrete
command (no need to run discovery from scratch).

## Stack

- **Language**: Python 3.11+
- **Framework**: FastAPI
- **Package Manager**: pip
- **Testing**: pytest + `fastapi.testclient`
- **Persistence**: in-memory list (demo; the discovery proposes SQLite + SQLAlchemy)

## Structure

```text
python-fastapi/
├── .quinoto-spec/
│   ├── discovery/                 # 8 files (01..08) + README index
│   ├── proposals/users-api/       # proposal + user stories + tasks (completed)
│   ├── changelog/                 # v2 entry for the proposal
│   └── prefix-registry.md         # prefix USRS-9k1m
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI app + / and /health
│   ├── models.py                  # User and UserCreate (pydantic)
│   └── routes/
│       ├── __init__.py
│       └── users.py               # User CRUD
├── tests/
│   ├── __init__.py
│   ├── test_main.py
│   └── test_users.py
├── requirements.txt
└── README.md
```

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
uvicorn app.main:app --reload

# Run tests
pytest -v

# Run with coverage
pytest --cov=app --cov-report=term-missing
```

## Usage with QuinotoSpec

### 0. See where you stand
```bash
@quinotospec.help
```

### 1. Discovery (already generated in this example)
```bash
@quinotospec.discovery
```

### 2. Create Proposal
```bash
@quinotospec.create-proposal
# Description: "Add JWT authentication with refresh tokens"
```

### 3. Generate Stories and Tasks
```bash
@quinotospec.create-user-stories --slug auth-jwt
@quinotospec.create-tasks --slug auth-jwt
```

### 4. Implement
```bash
@quinotospec.apply --task-id TSK-AUTH-001
```

## What the `.quinoto-spec/` shows

| Artifact | Where to look | What to learn |
|----------|---------------|---------------|
| Discovery | `discovery/01..08` | Context the agent reads before proposing |
| Proposal | `proposals/users-api/proposal.md` | Scope, alternatives, risks, and verification plan |
| Stories | `proposals/users-api/user-stories.md` | Value + verifiable acceptance criteria |
| Tasks | `proposals/users-api/USRS-9k1m_tasks.md` | Atomic breakdown with states |
| Changelog v2 | `changelog/2026-08-01-USRS-9k1m-users-crud.md` | Append-only delivery log |
| Prefixes | `prefix-registry.md` | Unique ID per proposal (`USRS-9k1m`) |

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Health check |
| GET | `/health` | Status |
| GET | `/users/` | List users (with trailing slash) |
| POST | `/users/` | Create user (with trailing slash) |
| GET | `/users/{id}` | Get user |
