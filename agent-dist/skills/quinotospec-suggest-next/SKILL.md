---
name: quinotospec-suggest-next
description: Suggests the next task to execute by analyzing the active proposal's task file. Detects dependencies and logical order.
---

# Skill: Suggest Next

> For global navigation (when there is no active proposal or you don't know which workflow to use), use `/quinotospec.help` first. This skill resolves the next task *within* a proposal.

Analyzes the current state of a proposal's tasks and suggests which one should be executed next, respecting dependencies and numeric order.

## Execution Instructions

### Step 1 - Receive parameters

Receive one of:
- `--task-id {{TASK_ID}}` (e.g. `TSK-AUTH-a1b2-001`): derives US_ID and searches in the proposal
- `--proposal-slug {{SLUG}}`: searches for next task across the entire proposal, not just the current story
- `--us-id {{US_ID}}` + `--proposal-slug {{SLUG}}`: searches for next task in a specific story

### Step 2 - Derive context

If `--task-id` was used:
1. Query `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json`.
2. Find the task's `raw_id` or `canonical_id` in the snapshot.
3. Get the story from `story_ids` (`story_id` is the first one); never derive it from the task number.
4. Find the `*_tasks.md` file that contains that explicit relation.

### Step 3 - Find next task

1. Use the common contract to read `status`, `dependencies` and `story_id`; accepts canonical and legacy tables.
2. Iterate tasks by numeric `canonical_id`.
3. A task is ready if `status == pending` and all its dependencies are `completed`.
4. The first task meeting both conditions is the next one.
5. `all_tasks.md` is a derived index and should not duplicate candidates.

### Step 4 - Formulate suggestion

Respond with one of these 3 messages:

**Case A - There is a next task in the same story:**
```
Next task: {{NEXT_TASK_ID}} — {{NEXT_TASK_DESCRIPTION}}
Do you want to continue? Run: @quinotospec.apply --task-id {{NEXT_TASK_ID}}
```

**Case B - No more tasks in this story, but there are tasks in the proposal:**
```
No more pending tasks in {{US_ID}}.
Next story with tasks: {{NEXT_US_ID}}
First task: {{NEXT_TASK_ID}} — {{NEXT_TASK_DESCRIPTION}}
```

**Case C - All proposal tasks completed:**
```
Proposal {{PROPOSAL_SLUG}} completed! All tasks are [x].
```

### Step 5 - Alternative mode (--next to skip)

If `--next` is used, find the second-to-last `[x]` and suggest the task after it (useful when manually skipping a task).

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--task-id {{ID}}` | Current task ID (derives context automatically) |
| `--proposal-slug {{SLUG}}` | Search across the entire proposal, not just the current story |
| `--us-id {{US_ID}}` | Search for next task in a specific user story |
| `--next` | Skip the current task (finds the next one after the last completed) |

## Examples

```
@quinotospec-suggest-next --task-id TSK-AUTH-a1b2-001
@quinotospec-suggest-next --proposal-slug auth-jwt
@quinotospec-suggest-next --us-id US-AUTH-a1b2-001 --proposal-slug auth-jwt --next
```

## Notes

- If the task file doesn't exist, return an error with suggestion: "Run @quinotospec.create-tasks first."
- If there is no discovery, warn but continue.
- This skill also runs automatically at the end of `@quinotospec.apply`.
