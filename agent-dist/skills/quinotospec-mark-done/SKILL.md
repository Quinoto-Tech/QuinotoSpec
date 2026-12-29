---
name: quinotospec-mark-done
description: Automates marking tasks as completed, updating tracking files, and moving completed artifacts to the _archived/ folder.
---

# Skill: Mark Done

Use this skill when the user indicates that a technical task (`TSK-MNEM-suffix-NNN`) has been completed. Before modifying states, run `quinotospec-verify-before-done`; then update the tracking files using the common contract and, if the element is 100% complete, move it to `_archived/`.

## Execution Instructions

### Individual Mode

#### Step 0 — Verify before modifying states

1. Run `quinotospec-verify-before-done` with the `TASK_ID` and the task evidence.
2. Validate `.quinoto-spec/evidence/{{TASK_ID}}/verify-before-done.json` with `evidence_validate.py --kind verify-before-done --require --json`.
3. Run the Goldfish pass with a context-free subagent (proposal + tasks only) and validate `.quinoto-spec/evidence/{{TASK_ID}}/goldfish.json` with `evidence_validate.py --kind goldfish --require --json`.
4. Review each DoD criterion, tests, lint, typecheck, and the diff.
5. If evidence is missing, the Goldfish does not explain the scope, or a verification fails, stop the process and keep the task in `in_progress` or `blocked`.
6. Only after a successful gate, proceed with marking the checkbox or moving files.

#### Step 1 — Mark the task as completed

1. Run `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json` and locate the `canonical_id` of the task.
2. Find the `*_tasks.md` file containing the task ID; do not assume the filename contains the story ID.
3. If the ID does not exist, notify the user and stop the process.
4. Change the `Status` column (`Estado` in Spanish artifacts) from `[ ]` to `[x]` for that task. In legacy format, change the equivalent checkbox or status label.

#### Step 2 — Check task file completeness

- Consult the normalized contract and count tasks with `status: pending`, `blocked`, or `unknown`.
- If all tasks in the story have `status: completed`:
  1. Move the file to `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/_archived/{{TASKS_FILE}}`.
  2. Go to Step 3.
- If there are still pending tasks, go directly to Step 4.

#### Step 3 — Check User Story completeness

- Find the story by the `Related Story` field (`Historia Relacionada` in Spanish artifacts) of the tasks, not by numeric similarity.
- If all tasks in that story are `completed` and there are no stories with pending tasks:
  1. Move `user-stories.md` to `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/_archived/user-stories.md`.
  2. Update `**Status:**` in `proposal.md` to `✅ Completed`. If the proposal uses `**Estado:**`, keep that label and write `✅ Completada`; never add a second status field.
  3. Run the contract validator again before archiving the complete proposal.

#### Step 4 — Record in Changelog

Run the `quinotospec-update-changelog` skill with:
- **Action Title**: Task Completed: {{TSK_ID}}
- **Summary**: Task '{{TSK_ID}}' belonging to story '{{US_ID}}' in proposal '{{PROPOSAL_SLUG}}' was completed.

### Bulk Mode (Multiple Tasks)

#### Step 0 — Verify the batch

Run `quinotospec-verify-before-done` and validate `evidence_validate.py` for each task, both `verify-before-done` and `goldfish`, before modifying any checkbox. If a task fails the gate, process only the allowed tasks and report the block on the others.

Use `--bulk` or `-b` to mark multiple tasks at once:

```bash
/quinotospec-mark-done TSK-AUTH-a1b2-001,TSK-AUTH-a1b2-002,TSK-AUTH-a1b2-003 --bulk
```

#### Step 1 — Process task list

1. Receives array of task IDs: `[TSK-AUTH-a1b2-001, TSK-AUTH-a1b2-002, ...]`
2. For each ID:
   - Find and mark as completed `[x]`
   - Accumulate successes and errors

#### Step 2 — Check completeness per US

After processing all tasks:
- For each affected US, check if all its tasks are complete
- If US is complete, move to `_archived/`

#### Step 3 — Consolidate Changelog

- A single changelog entry for all tasks
- **Title**: Bulk Task Completion: {{COUNT}} tasks
- **Summary**: {{COUNT}} tasks were completed: {{ID_LIST}}

### Force Mode (Force Archive)

Use `--force` to move to archive even if not 100% complete:

```bash
/quinotospec-mark-done US-AUTH-a1b2-001 --force
```

⚠️ **Warning**: This will archive the task file even if it has pending tasks.

## Pre-Completion Validation

Full validation is delegated to `quinotospec-verify-before-done` and the evidence contract:

1. Read `01-stack-profile.md` to get the stack commands.
2. Run focused tests and, when risk requires it, the full suite.
3. Run available lint and typecheck.
4. Associate each DoD criterion with fresh evidence.
5. If a check fails or cannot be run, stop the state change and report the block.

`--skip-tests` can only be used for a secondary check with explicit confirmation; it never skips `quinotospec-verify-before-done` or the `goldfish` evidence. Documentation or configuration tasks use an equivalent deterministic validation and must justify why they do not require a behavioral test.
## Flags

| Flag | Description |
|------|-------------|
| `--bulk` `-b` | Process multiple comma-separated tasks |
| `--force` `-f` | Force archive without declaring `completed`; requires double confirmation |
| `--skip-changelog` | Do not update changelog (testing only) |
| `--dry-run` | Simulate without making real changes |
| `--skip-tests` | Skip only a secondary check; does not skip verify-before-done |

## Error Handling

- If tests fail -> Do not mark as completed, list failures
- If the task file does not exist -> notify: *"Task file for {{US_ID}} not found in proposal {{PROPOSAL_SLUG}}."*
- If the task ID does not exist in the file -> notify: *"ID {{TSK_ID}} was not found in the task file."*
- If `_archived/` does not exist, create it before moving files.
- If bulk and partial fails -> report which tasks failed and which were completed successfully
- If `--force` is used with pending tasks -> requires double confirmation
