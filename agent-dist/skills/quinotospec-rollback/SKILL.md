---
name: quinotospec-rollback
description: Undoes changes made by QuinotoSpec workflows when validation fails or the user requests it.
---

# Skill: Quinotospec Rollback

Use this skill to undo changes made during workflow execution. Useful when:
- A validation fails after creating files
- The user changes their mind
- Partial state needs to be cleaned up

## Rollback Types

### 1. Changelog Rollback

Records a revert without deleting history.

```bash
/quinotospec-rollback --type changelog --entry {{ENTRY_ID}}
```

**Actions**:
1. Query `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json`.
2. Identify the target v2 or v1 entry.
3. Create a new v2 entry with type `revert` and reference to the original entry.
4. Never delete or rewrite an existing entry.

### 2. Proposal Rollback

Undoes the creation of a complete proposal.

```bash
/quinotospec-rollback --type proposal --slug stripe-migration
```

**Actions**:
1. Move the folder `.quinoto-spec/proposals/{{SLUG}}` to `_archived/`
2. Remove the prefix from `prefix-registry.md`
3. Run changelog rollback

### 3. User Story Rollback

Undoes the creation of a user story.

```bash
/quinotospec-rollback --type user-story --slug stripe-migration --us-id US-STRP-001
```

**Actions**:
1. Delete `{{US_ID}}_tasks.md`
2. Remove the entry in `user-stories.md`
3. Run changelog rollback

### 4. Task Rollback

Undoes marking a task as completed.

```bash
/quinotospec-rollback --type task --slug stripe-migration --task-id TSK-STRP-001
```

**Actions**:
1. Change `[x]` to `[ ]` in the tasks file
2. If the task was archived, move from `_archived/` back
3. Run changelog rollback

### 5. Full Rollback

Undoes everything done in a specific session/date.

```bash
/quinotospec-rollback --type full --since "2024-01-15"
```

**Actions**:
1. Identify all changes since the given date
2. Ask the user what they want to revert
3. Execute selective rollback

## Flags

| Flag | Description |
|------|-------------|
| `--type` | Type: `changelog`, `proposal`, `user-story`, `task`, `full` |
| `--slug` | Proposal slug |
| `--us-id` | User story ID |
| `--task-id` | Task ID |
| `--since` | Date for full rollback |
| `--entry` | ID or name of the changelog entry to revert |
| `--dry-run` | Show what will be reverted without making changes |
| `--confirm` | Skip confirmation (for scripting) |

## Error Handling

- If the file doesn't exist → *"Element to revert not found"*
- If it was previously archived → *"Element is already in archive"*
- If there are dependencies (e.g., task has children) → Warn and ask for confirmation

## Usage Example

```bash
# See what will be reverted without making changes
/quinotospec-rollback --type proposal --slug auth-jwt --dry-run

# Revert a proposal
/quinotospec-rollback --type proposal --slug auth-jwt --confirm

# Rollback multiple tasks
/quinotospec-rollback --type task --slug auth-jwt --task-id TSK-AUTH-a1b2-001,TSK-AUTH-002 --confirm
```

## Post-Rollback Validation

After running rollback, execute `quinotospec-validate` to ensure the system is in a consistent state.
