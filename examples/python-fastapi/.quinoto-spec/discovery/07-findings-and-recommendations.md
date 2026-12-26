# 07 — Findings and recommendations

## Technical debt

| # | Finding | Impact | Recommendation |
|---|---------|--------|----------------|
| 1 | In-memory list persistence | Volatile data; not suitable for production | SQLAlchemy + SQLite, as already suggested in `05-data-and-services.md` |
| 2 | `sqlalchemy`, `python-jose` and `passlib` declared but unused | Slower installation and larger attack surface | **Resolved**: removed from `requirements.txt` (added when the feature is implemented) |
| 3 | `id = len(users_db) + 1` | Repeatable ids if deletion is added | Monotonic counter or database `id` |
| 4 | `email` without format validation | Accepts invalid values | `EmailStr` (`pydantic[email]`) |
| 5 | No pagination in `GET /users` | Response grows without limit | `limit`/`offset` with defaults |
| 6 | No example CI | A regression goes unnoticed | `pytest` workflow on every push |
| 7 | No `CORS` or auth | Unusable outside localhost | Define before exposing it |

## What's good and worth keeping

- Separate contracts (`User` vs `UserCreate`): avoids accepting `id` from the client.
- One router per resource with its own prefix.
- Tests with `TestClient`, without starting a real server.
- Fixed versions in `requirements.txt`.

## Suggested next steps

1. Migrate to SQLite + SQLAlchemy behind `app/db.py` (contract doesn't change).
2. Add `EmailStr` and a validation test (422).
3. Implement `DELETE /users/{id}` and only then review the id strategy.
4. Add example CI workflow.
