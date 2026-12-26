---
name: quinotospec-battle-frenzy
description: Parallel execution of multiple agents for massive tasks
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.battle-frenzy` command delegates here by file.

# Skill: Battle Frenzy

Executes multiple subagents in parallel for massive tasks.

---

## Concept

Battle Frenzy divides large tasks into independent chunks and executes them in parallel:
- Analyzes the task and determines if it is parallelizable
- Divides into chunks of up to 5 simultaneous workers
- Executes using subagents in parallel
- Consolidates results

---

## Commands

| Command | Description |
|---------|-------------|
| `@quinotospec.battle-frenzy` | Full execution |
| `@quinotospec.battle-frenzy --dry-run` | Show division only |
| `@quinotospec.battle-frenzy --limit N` | Limit to N agents |

---

## Execution Flow

### Step 1 — Task Splitter
Run skill `quinotospec-swarm-task-splitter`:
- Analyzes the massive task
- Determines if it is parallelizable
- Generates `chunks.json` with independent chunks

### Step 2 — Validation
If `--dry-run`: show chunks and ask for confirmation

### Step 3 — Swarm Executor
Run skill `quinotospec-swarm-executor`:
- Reads `chunks.json`
- Groups chunks by dependencies (waves)
- Executes in parallel (max 5)
- Collects results

### Step 4 — Consolidation
Combine results and generate report:
- Show summary
- Detail successes and failures
- Offer next action

### Step 5 — Changelog (MANDATORY, unless `--dry-run`)
If NOT executed with `--dry-run` (i.e., if there was actual chunk execution), you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Battle Frenzy Executed: {{ORIGINAL_TASK}}
- **Summary**: Executed {{N}} chunks in parallel ({{WAVES}} waves). Result: {{SUCCESSFUL}}/{{N}} successful. Report at `.quinoto-spec/swarm/results.json`.

If executed with `--dry-run`, skip this step — there were no real changes.

---

## Session Example

```
👤: @quinotospec.battle-frenzy Migrate 10 endpoints to v2
🤖: 🪓 **Battle Frenzy: Analysis**

    Analyzing task: Migrate 10 endpoints to v2
    Is it parallelizable? ✅ Yes (independent)

    Dividing into chunks...
    → SWARM-001: /users
    → SWARM-002: /products
    → SWARM-003: /orders
    → SWARM-004: /payments
    → SWARM-005: /notifications
    → SWARM-006: /auth
    → SWARM-007: /profile
    → SWARM-008: /settings
    → SWARM-009: /reports
    → SWARM-010: /webhooks

    Total: 10 chunks, 5 parallel, 2 waves

    ⚡ Executing in parallel...
    Wave 1: [SWARM-001 to SWARM-005] → ✅✅✅✅✅
    Wave 2: [SWARM-006 to SWARM-010] → ✅✅✅✅✅

🪓 **Battle Frenzy: Completed**
    ✅ 10/10 successful (45s)
    📊 Report: .quinoto-spec/swarm/results.json

👤: @quinotospec.battle-frenzy --dry-run
🤖: 🪓 **Battle Frenzy: Dry Run**

    Generated chunks (not executed):
    ├── SWARM-001: /users
    ├── SWARM-002: /products
    └── ...

    To execute: @quinotospec.battle-frenzy
```

---

## Error Handling

| Error | Action |
|-------|--------|
| Not parallelizable | Recommend `@quinotospec.apply` |
| Some chunks fail | Partial results (continues) |
| Timeout | Mark chunk as timeout |

---

## Generated Files

```
.quinoto-spec/swarm/
├── chunks.json     # Task division
├── results.json    # Consolidated results
└── errors.json     # Errors if any
```
