---
name: quinotospec-complexity-router
description: Adaptive complexity routing — classifies a change as Quick Fix, Simple, Complex or Enterprise and routes to the corresponding workflow and gates.
---

# Skill: Quinotospec Complexity Router

> Not all changes deserve the same ceremony. This router decides how much process to apply based on actual scope, without skipping critical gates.

## When to use

- At the start of `/quinotospec.apply` or `/quinotospec.quick-dev`
- Before opening a proposal: validate whether the change actually needs one
- When the user asks for "something quick" and a decision is needed without degrading quality
- To justify during review why a change does not require user stories

## Invocation

```bash
python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files 2 --services 1 --json
python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files 1 --description "typo in README"
python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files 8 --services 2 --auth --json
```

## Tracks

| Track | Depth | Trigger | Workflow |
|-------|-------|---------|----------|
| **Quick Fix** | Minimal spec -> direct implementation | `<=1` file, `1` service, no DB/auth/API | `/quinotospec.fix` |
| **Simple** | Lightweight tech-spec -> tasks -> implementation | `2-3` files, `1` service | `/quinotospec.quick-dev` |
| **Complex** | Spec -> design -> US -> tasks | `4-10` files, or DB/auth/public API, or `>1` service | `/quinotospec.create-proposal` |
| **Enterprise** | Full SDLC + constitution + compliance | `>10` files, `>2` services, regulated context | `/quinotospec.flow` |

## Signals evaluated

| Signal | Flag | Minimum effect |
|--------|------|----------------|
| Estimated files | `--files N` | Defines base track (`1/3/10`) |
| Affected services | `--services N` | `>1` -> Complex; `>2` -> Enterprise |
| Teams involved | `--teams N` | `>1` -> Complex |
| Database / migration | `--db` | Complex |
| Authentication / authorization | `--auth` | Complex |
| Public API | `--public-api` | Complex |
| Compliance / regulation | `--regulated` | Enterprise |
| Free-form description | `--description "..."` | Adjusts by keywords |
| Manual override | `--override TRACK` | Forces the chosen track |

No signal can *lower* the track below what another imposes: signals only escalate (`quick_fix < simple < complex < enterprise`).

## `--json` output

```json
{
  "schema_version": 1,
  "track": "complex",
  "label": "Complex",
  "depth": "Spec -> design -> US -> tasks -> implementation",
  "needs_proposal": true,
  "recommended_workflow": "/quinotospec.create-proposal",
  "gates": ["tdd", "verify-before-done", "validate", "review"],
  "signals": {"files": 8, "services": 2, "db": false, "auth": true},
  "rationale": ["..."]
}
```

## Rules

- The router only recommends: the user can force `--override` and the decision is recorded in `rationale`.
- `enterprise` never omits constitution, evidence or human approval gates.
- If the change touches security, data or public API, the minimum is `complex` even for a single file.
- The result must be recorded in the context of the chosen workflow (tech-spec or proposal).
