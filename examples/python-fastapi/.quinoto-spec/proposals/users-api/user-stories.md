# User Stories — CRUD Users API (USRS-9k1m)

## US-001 — List users

**As** an API consumer
**I want** to list registered users
**so that** I can see the current state of the system

**Acceptance criteria**
- [x] `GET /users/` responds 200 with JSON list
- [x] Empty list initially

## US-002 — Create user

**As** an API consumer
**I want** to create a user with username and email
**so that** I can register new accounts

**Acceptance criteria**
- [x] `POST /users/` responds 201 with the created user (includes `id`)
- [x] Field validation via pydantic

## US-003 — Get user by id

**As** an API consumer
**I want** to query a user by their id
**so that** I can see their data

**Acceptance criteria**
- [x] `GET /users/{id}` responds 200 if it exists
- [x] Responds 404 if it doesn't exist
