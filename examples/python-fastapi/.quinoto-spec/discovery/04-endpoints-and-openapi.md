# 04 — Endpoints and contract

There is no versioned OpenAPI file: FastAPI generates the schema at runtime
(`/docs` for Swagger UI and `/openapi.json` for the contract).

## Endpoints

| Method | Route | Body | OK Response | Errors |
|--------|-------|------|-------------|--------|
| GET | `/` | — | 200 `{"status":"ok","message":"..."}` | — |
| GET | `/health` | — | 200 `{"status":"healthy"}` | — |
| GET | `/users/` | — | 200 `[User]` | — |
| POST | `/users/` | `UserCreate` | 201 `User` | 422 if body doesn't validate |
| GET | `/users/{user_id}` | — | 200 `User` | 404 if not found |

## Input and output models

```text
UserCreate (input)        User (output)
-------------------       ---------------------
username: str             id: int
email: str                username: str
                          email: str
```

## Usage example

```bash
curl -s -X POST localhost:8000/users/ \
  -H 'Content-Type: application/json' \
  -d '{"username":"ada","email":"ada@example.com"}'
# {"id":1,"username":"ada","email":"ada@example.com"}

curl -s localhost:8000/users/1
curl -s localhost:8000/users/99    # {"detail":"User not found"} (404)
```

## Contract notes

- Collection routes have a **trailing slash** (`/users/`) because of how the
  router is declared (`APIRouter(prefix="/users")` + `@router.get("/")`).
  `/users` without slash responds **307** to `/users/` (Starlette's
  redirect_slashes): if consumed from a client that doesn't follow redirects,
  the body arrives empty. The example tests use `/users/`.

- The `id` is derived from `len(users_db) + 1`: if users are deleted in the
  future, ids may repeat. There's no delete endpoint today, so it doesn't happen.
- `email` is not validated with `EmailStr` (pydantic allows it with `pydantic[email]`).
- There's no pagination or filters: `GET /users` returns the complete list.
