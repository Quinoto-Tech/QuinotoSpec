# Stack Profile — python-fastapi (example)

- **Language**: Python 3.11+
- **Framework**: FastAPI (REST API)
- **Testing**: pytest + fastapi.testclient
- **Persistence**: in-memory list (demo; in production: SQLite + SQLAlchemy)
- **Test command**: `pytest -v`
- **Dev server**: `uvicorn app.main:app --reload`

## Quick commands

| Action | Command |
|--------|---------|
| All tests | `pytest -v` |
| Single test | `pytest tests/test_users.py::test_create_user` |
| Dev server | `uvicorn app.main:app --reload` |
