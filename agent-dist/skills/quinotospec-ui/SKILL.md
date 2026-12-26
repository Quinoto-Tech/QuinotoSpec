---
name: quinotospec-ui
description: Local read-only web dashboard over .quinoto-spec/ — discovery, proposals, tasks, changelog and constitution without modifying files. (In development)
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.ui` command delegates here by file.

# Skill: Ui

Local web dashboard that presents the state of `.quinoto-spec/` in the browser. It is an observability companion: **it does not run workflows or modify files**.

**When to use:**

- Review overall state before resuming work
- Share project state with someone unfamiliar with the workflow
- Verify evidence and pending gates visually

**When NOT to use:**

- To implement or apply tasks -> use `@quinotospec.apply`
- To edit proposals or tasks -> edit the artifacts through the owning workflows

## Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--root PATH` | No | Project root with `.quinoto-spec/` (default: `.`) |
| `--roots LIST` | No | Comma-separated list of roots for the central multi-project panel |
| `--host HOST` | No | Listen host (default: `127.0.0.1`) |
| `--port N` | No | Port (default: `8765`; `0` = ephemeral) |
| `--no-browser` | No | Do not open the browser automatically |
| `--stop` | No | Stop running UI server instances and exit |
| `--json` | No | Print JSON summary and exit |

## Step 1 — Verify the project

1. Check that `agent-dist/ui/server.py` exists.
2. If `.quinoto-spec/` doesn't exist, warn that the UI will show an empty project (not an error).
3. If the project has multiple repositories (Bifrost), use `--roots "r1,r2"` for the central multi-project panel (or one instance per `--root`).

## Step 2 — Launch the server

```bash
python3 -B agent-dist/ui/server.py --root . --port 8765
```

The command prints the URL and opens the browser unless `--no-browser`. Stop with `Ctrl+C`.

## Step 3 — Navigate

Pages: `/` (panel), `/projects` (multi-project panel), `/proposals`, `/proposals/<slug>`, `/tasks`, `/changelog`, `/discovery`, `/constitution`. Full summary is at `/api/summary`.

For multiple repositories (Bifrost) use `--roots "path1,path2"` (or multiple instances with `--root`); the project selector in the header filters views by `?project=`.

## Step 4 — Shutdown

1. Stop the server (Ctrl+C) or `python3 -B agent-dist/ui/server.py --stop`.
2. Do not record changes in the changelog: the UI is read-only and produces no modifications.

## Rules

- The UI never writes to `.quinoto-spec/`; if you need to modify state, use the owning workflow.
- Do not add external dependencies (pip/npm/CDN): the package is stdlib-only.
- If you add a page, extend `readers.py` (data) and `templates.py` (HTML), not business logic.
- Run `tests/test-ui.sh` before closing UI changes.


## When to use

- Get an overview of discovery, proposals, stories, tasks and changelog state
- Review evidence and pending gates without opening Markdown files
- Onboarding someone new to the project

## Invocation

```bash
python3 -B agent-dist/ui/server.py --root . --port 8765
python3 -B agent-dist/ui/server.py --root . --port 0 --no-browser   # ephemeral port (tests)
python3 -B agent-dist/ui/server.py --root . --json                   # JSON summary and exit
```

Opens `http://127.0.0.1:8765` (or the indicated port).

## Pages

| Route | Content |
|------|-----------|
| `/` | Panel: alerts, counters and proposals table |
| `/proposals` | Full listing (active and archived) |
| `/proposals/<slug>` | Detail: user stories, tasks, evidence and metadata |
| `/tasks` | Multi-proposal Kanban (pending, in progress, blocked, completed) |
| `/changelog` | v1/v2 timeline with summary and time saved |
| `/discovery` | Discovery files and freshness (30-day limit) |
| `/constitution` | State, principles and full document |
| `/api/summary` | Full state in JSON (`schema_version` implicit by stable structure) |
| `/health` | Healthcheck |

## Guarantees

- **Read-only**: the server never writes to `.quinoto-spec/` or the repository.
- **Stdlib only**: `http.server` + `urllib`; no pip, no bundler, no CDN.
- **Offline**: CSS and HTML are served from `agent-dist/ui/templates.py`.
- **Python 3.8+**: compatible with the package minimum.

## Error handling

- Project without `.quinoto-spec/`: shows an empty project with notice, does not fail.
- Malformed file: the page responds 200 with what it could read; a read error responds 500 with the message, without crashing the server.
- Port occupied: `OSError` at startup; use `--port 0` or change the number.

## Tests

`tests/test-ui.sh` validates readers against the fixture and exercises all endpoints with an ephemeral server.

## Extending

- Data: `agent-dist/ui/readers.py` (pure functions, JSON-serializable, no writes).
- HTML: `agent-dist/ui/templates.py` (no Jinja or CDN; CSS in `STYLE`).
- Routes: `agent-dist/ui/server.py`.
- If you add a page, add its link in `NAV` (templates.py) and a check in `tests/test-ui.sh`.
