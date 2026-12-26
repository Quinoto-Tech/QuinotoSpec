# 05 — Data and services

## Models

| Model | Fields | Usage |
|-------|--------|-------|
| `User` | `id:int`, `username:str`, `email:str` | API response |
| `UserCreate` | `username:str`, `email:str` | Body of `POST /users` |

Both live in `app/models.py` and are pydantic v2 (`.model_dump()` in the router).

## Persistence

| Aspect | Current state |
|--------|---------------|
| Storage | In-memory list (`users_db` in `app/routes/users.py`) |
| Migrations | Not applicable |
| Transactions | Not applicable |
| Lifetime | Lost on process restart |

## External services

None. The example makes no outgoing calls and requires no credentials.

## Declared dependencies and their actual use

| Package | Used | For what |
|---------|------|----------|
| `fastapi`, `uvicorn` | Yes | App and dev server |
| `pydantic` | Yes (via fastapi) | `User` and `UserCreate` |
| `pytest`, `httpx`, `pytest-cov` | Yes | Test suite and coverage |

Open ranges (`>=x,<y`) so it installs on Python 3.11-3.15. The old exact pins
(`fastapi==0.104`, `pydantic==2.5`) don't have wheels for 3.13+ and failed
compiling `pydantic-core`.

If migrating to a real database, the change is limited to `app/routes/users.py`
(SQLAlchemy session) and a new `db.py`; the contracts in `app/models.py` don't
change. `SQLAlchemy` is added **when implemented**, not before.
