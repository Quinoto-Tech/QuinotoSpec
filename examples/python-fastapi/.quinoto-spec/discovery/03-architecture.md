# 03 — Architecture

## Style

Single-layer monolith with separation by responsibility, no persistence layer:
the example prioritizes readability over production realism.

```text
HTTP request
    |
    v
app/main.py          FastAPI app, mounts routers and exposes / and /health
    |
    v
app/routes/users.py  /users router: validates input, applies rules, responds
    |
    v
app/models.py        Pydantic contracts: User (output) and UserCreate (input)
```

## Decisions

| Decision | Reason | Consequence |
|----------|--------|-------------|
| Persistence in list (`users_db`) | Zero external dependencies for a demo | Data is lost on restart |
| Separate router per resource | Show the structure that grows with the project | One file per resource |
| `APIRouter(prefix="/users")` | Prefix lives in one place | Changing the base route is one line |
| No service layer | Example doesn't justify extra abstraction | Logic lives in the router |
| `from app.routes import users` | Absolute import, no surprises | Requires running from the example root |

## Write flow

1. FastAPI parses the body against `UserCreate` (422 if validation fails).
2. The router assigns `id = len(users_db) + 1` and builds the `User`.
3. It's added to `users_db` and 201 is returned with the output model.

## Known limits

- `users_db` is global to the process: no isolation between concurrent write
  requests or between uvicorn workers.
- `sqlalchemy` appears in `requirements.txt` but is not imported (see `07-findings`).
