# 06 — DevOps, CI and security

## Local execution

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload        # dev server + Swagger at /docs
pytest -v                            # suite
pytest --cov=app --cov-report=term-missing
```

## CI

This example **does not** include its own workflow: the repo's CI (`QuinotoSpec`)
validates the package, not each example. The example has `requirements.txt` and
`tests/`, but nothing runs them automatically.

If this example is copied as the base of a real project, the first step is to add
your own workflow (`pytest` on every push) because the example's gate doesn't exist.

## Dependencies

- Ranges (`>=x,<y`) in `requirements.txt`, no `pip-tools` or lockfile with hashes.
- Only used dependencies: `sqlalchemy`, `python-jose` and `passlib` were removed
  because they were declared but unused (see `07-findings`).
- No automatic dependency auditing (no `pip-audit` or Dependabot).

## Security

| Topic | State |
|-------|-------|
| Authentication | Not implemented (out of scope for the example) |
| Authorization | Not applicable |
| Input validation | pydantic on the body; `email` without `EmailStr` |
| Secrets | None in the repo |
| CORS | Not configured (FastAPI default) |
| Rate limiting | Not implemented |

## Risks accepted in a demo

In-memory data, no auth and no CORS are acceptable for a playground and **must not**
be copied to a production project without resolving them.
