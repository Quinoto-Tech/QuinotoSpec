---
name: quinotospec-valkyrie
description: The Chooser of the Slain — intelligent proposal triage. Chooses what lives, what dies, and what goes to Valhalla (archive).
---

# Skill: Quinotospec Valkyrie — The Chooser of the Slain

> Valkyrie chooses on the battlefield. This skill chooses in your backlog.

## When to Use

- `quinotospec.status` shows 3+ active proposals and you don't know which to prioritize
- `conflict-detector` reports overlap — Valkyrie decides merge order
- As input to `sprint.plan` for ranking

## Invocation

```bash
/quinotospec-valkyrie                          # ranks active proposals
/quinotospec-valkyrie --suggest-next           # integrates global suggest-next
/quinotospec-valkyrie --json                   # machine-readable output
```

## Behavior

### Scoring (0-100)

```
score = 0.30*impact + 0.25*urgency + 0.20*risk_inverse + 0.15*debt_relief + 0.10*deps_ready
```

- **impact**: # affected services + # P1 user stories (from user-stories.md)
- **urgency**: age + `priority: P1` label in proposal.md
- **risk_inverse**: `1 - DREAD_avg/10` (from Heimdallr if it exists, otherwise 0.5)
- **debt_relief**: if proposal touches `07-findings` or `tiwaz-rune` finding → +20
- **deps_ready**: `artifact-engine` status `ready` vs `blocked` (DAG)

### Output

Ranked table:

```
# | Proposal | Score | Impact | ΔS | Conflicts | Next Action
1 | 2026-08-28-auth-jwt (AUTH-a1b2) | 84 | 3 svcs | +0.02 | none | ready → sprint.plan
2 | 2026-08-20-pay-v2 (PAY-c3d4)   | 62 | 2 svcs | +0.08 | overlaps PAY-a9 | blocked (needs delta-specs)
3 | 2026-07-01-legacy (LEG-x1)     | 31 | 1 svc  | -    | stale 60d | candidate archive
```

- `Next Action` mapped: `ready` → `suggest-next`, `blocked` → what is missing, `stale` (>60d without update) → `archive` candidate, `conflict` → `conflict-detector` detail

### Integration

- Reads `proposals/*/proposal.md` frontmatter + `user-stories.md` + `tiwaz-rune/*.json` + `conflict-detector` output
- Does not require an LLM — only parsing + formula
- `status.md` can invoke Valkyrie as a "Valhalla Priority" section

## Rules

- Never auto-archives — only suggests with `candidate archive` and requires confirmation
- If there is a Jormungandr cycle, score deps_ready = 0 and alert BLOCKING
