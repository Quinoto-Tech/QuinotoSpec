# Proposal: CRUD Users API

**Prefix**: USRS-9k1m
**Date**: 2026-08-01
**Status**: Completed (archived — didactic example)

## Executive Summary

Expose a minimal users CRUD (`/users`) with validation via pydantic and JSON responses. In-memory persistence for the demo; the production version would migrate to SQLite + SQLAlchemy.

## Alternatives Considered

1. **Direct SQLite** — more realistic, but adds dependencies to the demo. Discarded to keep the example minimal.
2. **PostgreSQL + Docker** — overkill for an onboarding example.

## Risks

- Data is lost on restart (accepted: demo)
- No authentication (out of scope)

## Verification Plan

- `pytest -v` green
- Manual endpoints with TestClient
