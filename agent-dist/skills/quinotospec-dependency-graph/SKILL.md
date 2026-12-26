---
name: quinotospec-dependency-graph
description: Generates an inter-service dependency map and detects contract drift between distributed system components
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.dependency-graph` command delegates here by file.

This workflow analyzes how system services communicate with each other, detects hidden dependencies and alerts on inconsistent API contracts.

**Precondition**: All sub-projects must have their `*/.quinoto-spec/discovery/` updated. Run `quinotospec.stack-discovery` if necessary.

---

## Step 1 — Service inventory

Scan the root and list all services with `/.quinoto-spec/discovery/`. For each one, extract from `04-endpoints-and-openapi.md` the list of exposed endpoints.

---

## Step 2 — Inter-service dependency detection

For each service, analyze the source code looking for HTTP calls to other internal services (fetch, axios, requests, httpx, etc.) or references to environment variables pointing to internal URLs (e.g. `API_URL`, `SERVICE_HOST`).

Build the dependency table:

| Consumer Service | Provider Service | Consumed Endpoint | Method | Found in |
| --- | --- | --- | --- | --- |
| [service-a] | [service-b] | `/api/users/{id}` | GET | `src/services/user.service.ts` |

---

## Step 3 — Contract Drift Detection

For each dependency identified in the previous step:
1. Look up the consumed endpoint in the provider service's `04-endpoints-and-openapi.md`.
2. Compare the expected contract (method, parameters, response) against what the consumer assumes.
3. If there is a discrepancy → mark as `⚠️ CONTRACT DRIFT`.

Results table:

| Consumer | Provider | Endpoint | Status | Detail |
| --- | --- | --- | --- | --- |
| service-a | service-b | `GET /users/{id}` | ✅ OK | Contracts aligned |
| service-c | service-b | `POST /orders` | ⚠️ DRIFT | Consumer sends `user_id`, provider expects `userId` |

---

## Step 4 — Shared resources and dependencies

Identify shared resources between services:
- **Databases**: Does more than one service write to the same schema/table?
- **Auth systems**: Which services share the same JWT/token provider?
- **Message brokers / queues**: Which services publish/consume from the same topics?

---

## Step 5 — Output file generation

Generate `.quinoto-spec/discovery/09-dependency-graph.md` with:

```markdown
# 🕸️ Dependency Graph — [Date]

## Dependency map (Mermaid)

```mermaid
graph TD
  ServiceA -->|GET /users/{id}| ServiceB
  ServiceC -->|POST /orders| ServiceB
```

## Dependency table
[step 2 table]

## ⚠️ Detected Contract Drift
[step 3 table, only DRIFT rows]

## Shared Resources
[step 4 findings]

## Recommendations
- [Suggested action for each detected DRIFT]
```

**MANDATORY Final Instruction (Changelog):**
Once completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Dependency Graph Generated
- **Summary**: Generated the dependency map in `.quinoto-spec/discovery/09-dependency-graph.md`. Detected contract drifts: [N].
