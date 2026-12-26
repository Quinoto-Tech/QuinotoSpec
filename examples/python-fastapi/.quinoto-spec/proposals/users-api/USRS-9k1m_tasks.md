# Tasks — USRS-9k1m / US-001 to US-003

## TSK-USR-001 — User model + users router

- **Story**: US-002
- **Status**: completed
- **Files**: `app/models.py`, `app/routes/users.py`
- **Details**: Pydantic models `User`/`UserCreate`; router with prefix `/users`; in-memory store.

## TSK-USR-002 — Register router in the app

- **Story**: US-001
- **Status**: completed
- **Files**: `app/main.py`
- **Details**: `app.include_router(users.router)`; health endpoints in main.

## TSK-USR-003 — Integration tests

- **Story**: US-001, US-002, US-003
- **Status**: completed
- **Files**: `tests/test_users.py`, `tests/test_main.py`
- **Details**: create (201), list (200), get non-existent (404), root/health.

## TSK-USR-004 — Final verification

- **Story**: all
- **Status**: completed
- **Command**: `pytest -v` → 5 passed
