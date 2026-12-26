# 08 — Product and agreements (DoR / DoD)

## Vision

Minimal REST API demo to show the QuinotoSpec flow end-to-end
(discovery → proposal → stories → tasks → changelog) on real code.

**Audience**: someone evaluating QuinotoSpec who wants to see a complete
`.quinoto-spec/` without spending tokens on their own project.

## Scope

| In | Out |
|----|-----|
| Basic user CRUD (list, create, get) | Update and delete |
| Validation with pydantic | Authentication and authorization |
| Tests with `TestClient` | Real database |
| Complete `.quinoto-spec/` as example | Example CI, deploy |

## Definition of Ready (DoR)

A task enters the pipeline if:

- [ ] There is an approved proposal with prefix registered in `prefix-registry.md`
- [ ] The user story has a verifiable acceptance criterion
- [ ] The file or module to touch is known
- [ ] The scope doesn't require an open product decision

## Definition of Done (DoD)

A task is considered done when:

- [ ] `pytest -v` is green (no new tests failing)
- [ ] The endpoint responds as documented in `04-endpoints-and-openapi.md`
- [ ] No dependencies were added without registering them in `05-data-and-services.md`
- [ ] The v2 changelog was updated with the corresponding entry
- [ ] The proposal was marked as completed in `proposal.md`

## Example agreements

- In-memory data is an **explicit** shortcut: it's not reported as a bug.
- Any new feature (auth, DB, delete) requires a new proposal, not a patch
  over `users-api`.
- The example is not deployed: there's no production environment to care for.

## Playground success metrics

- A new user runs `uvicorn` + `pytest` in less than 5 minutes.
- They can read the complete pipeline in `.quinoto-spec/` without opening the code.
