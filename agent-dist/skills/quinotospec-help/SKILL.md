---
name: quinotospec-help
description: Global contextual navigation — inspects .quinoto-spec/ from scratch and recommends the exact next command based on the real project state.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.help` command delegates here by file.

# Skill: Help

[MASTER INSTRUCTION]
You must inspect the complete state of `.quinoto-spec/` and respond with the next actionable step of the Proposal First cycle. You do not write project files: you only diagnose and guide.

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--json` | No | Emit structured diagnosis instead of a readable summary |
| `--root` `PATH` | No | Project root (default `.`) |
| `--stale-days` `N` | No | Discovery obsolescence threshold (default `30`) |

**Invocation:**

```bash
@quinotospec.help
@quinotospec.help --json
@quinotospec.help --stale-days 60
```

---

## Step 1 — Run the recommender

```bash
python3 -B agent-dist/skills/quinotospec-help/help.py --root . --json
```

- If the consumer project does not have the script (minimal install), inspect manually:
  1. `.quinoto-spec/` exists.
  2. `.quinoto-spec/discovery/*.md` exists and its date.
  3. `.quinoto-spec/proposals/*/proposal.md`, `user-stories.md`, and `*_tasks.md`.
  4. Checkboxes `- [ ]` / `- [x]` in the task files.

## Step 2 — Interpret the state

| Detected state | Recommendation |
|----------------|---------------|
| No `.quinoto-spec/` | `/quinotospec.init` and then `/quinotospec.discovery` |
| No discovery | `/quinotospec.discovery` |
| Discovery > `stale-days` | `/quinotospec.refresh-discovery` |
| No active proposals | `/quinotospec.create-proposal` |
| Proposal without `user-stories.md` | `/quinotospec.create-user-stories {slug}` |
| Proposal without `*_tasks.md` | `/quinotospec.create-tasks {slug}` |
| Pending tasks | `/quinotospec.apply {TASK_ID}` |
| All tasks completed | `/quinotospec-mark-done {slug}` and `/quinotospec.archive {slug}` |
| No pending actions | `/quinotospec.status` |

## Step 3 — Respond to the user

1. Present a 3-5 line summary: initialization, discovery (current/outdated), active proposals, and pending tasks.
2. Show the exact recommended command in a code block.
3. If there are multiple active proposals, list the next command for each and mark which has priority.
4. Offer to run the recommended command if the user confirms.

## Rules

- Read-only. Do not modify artifacts or states.
- Do not invent IDs: use those returned by `help.py` or those that appear literally in the task files.
- If `help.py` fails, degrade to manual inspection and report the error without blocking the user.
- Does not replace `/quinotospec.status`: `help` answers "what do I do now", `status` shows the full dashboard.


## When to use

- When resuming a project after days or weeks
- When you are not sure if the next step is discovery, proposal, stories, tasks, or archive
- Before `/quinotospec.status` if you only want the next actionable step
- In CI or scripts to verify the project did not end up in an incomplete state

## Invocation

```bash
/quinotospec.help
/quinotospec.help --json
python3 -B agent-dist/skills/quinotospec-help/help.py --root . --json
```

## Behavior

`help.py` inspects without writing anything:

| Signal | Source | Effect |
|--------|--------|--------|
| Project initialized | `.quinoto-spec/` | If missing, recommends `init` + `discovery` |
| Discovery present | `.quinoto-spec/discovery/*.md` | If missing, recommends `discovery` |
| Discovery outdated | Most recent mtime > `--stale-days` (30 by default) | Recommends `refresh-discovery` |
| Active proposals | `.quinoto-spec/proposals/*/proposal.md` | If none, recommends `create-proposal` |
| User stories | `proposals/{slug}/user-stories.md` | If missing, recommends `create-user-stories` |
| Tasks | `proposals/{slug}/*_tasks.md` | If missing, recommends `create-tasks` |
| Pending tasks | Checkboxes `- [ ]` / `| [ ] |` with `TSK-*` | Recommends `apply <TASK_ID>` |
| Completed tasks | Checkboxes `- [x]` | Recommends `mark-done` and `archive` |

## `--json` output

```json
{
  "schema_version": 1,
  "initialized": true,
  "discovery": {"present": true, "files": 8, "age_days": 4, "stale": false},
  "proposals": {"active": 1, "archived": 0, "items": []},
  "recommendations": [
    {"command": "/quinotospec.apply TSK-AUTH-a1b2-001", "reason": "...", "priority": "high"}
  ],
  "next_command": "/quinotospec.apply TSK-AUTH-a1b2-001"
}
```

Recommendations are sorted by priority (`high`, `medium`, `low`) and `next_command` is always the first one.
