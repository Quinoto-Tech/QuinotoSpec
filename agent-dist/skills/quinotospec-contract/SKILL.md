---
name: quinotospec-contract
description: Defines and validates the common contract for proposals, user stories, tasks, IDs, statuses and changelog with legacy compatibility.
---

# Skill: QuinotoSpec Contract

This skill is the operational source of truth for reading and validating QuinotoSpec artifacts without relying on ad hoc interpretation by each workflow.

## Canonical contract

- `proposal.md`: `**ID:**`, `**Prefix:**`, `**Creation Date:**`, `**Status:**`, `**Priority:**`, `**Complexity:**` and `**Affected Services:**`.
- `user-stories.md`: table with `ID`, `User Story`, `Acceptance Criteria`, `Priority`, `Estimation` and `Service`.
- `*_tasks.md`: table with `ID`, `Type`, `Title`, `Description`, `Related Story`, `Service`, `Files to Modify`, `Estimation`, `Priority`, `Dependencies` and `Status`.
- Canonical IDs: `US-MNEM-suffix-NNN` and `TSK-MNEM-suffix-NNN`, where `MNEM` contains four letters and `suffix` four alphanumeric characters.
- Canonical statuses: `proposed`, `in_progress`, `pending`, `completed`, `blocked`, `cancelled` and `archived`.
- Changelog: v2 in `.quinoto-spec/changelog/`; v1 is accepted as legacy input.

## Commands

```bash
python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json
python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json
```

The `validate` command is read-only. Returns exit code 1 on errors and also on warnings when using `--strict`.

## Legacy compatibility

The parser accepts `## US-...` and `## TSK-...` blocks, legacy tables, short IDs like `TSK-AUTH-001`, statuses expressed as `**Status**: completed` and checkboxes. `all_tasks.md` is recognized as a derived index and does not duplicate primary tasks.

A task may reference several stories (`US-001, US-002`) or every story of its proposal (`all`/`todas`). The JSON exposes them in `story_ids`; `story_id` keeps the first one.

Legacy artifacts should not be automatically rewritten. Normalization occurs at read time and in JSON output; content migration is performed through explicit merge.

## Integration

- `quinotospec-syntax-validate` uses this contract to decide whether an artifact is valid.
- `quinotospec-validate` uses it before creation or modification workflows.
- `status`, `suggest-next`, `mark-done` and `archive` must interpret IDs and statuses from the same API.
- `update-changelog` and `changelog-view` must consult the parser to avoid v1/v2 divergence.
- Rollback never deletes a v2 entry: it adds a reversal or equivalent status entry.

## Output

The JSON includes `raw_id`, `canonical_id`, `prefix`, `status`, `source_path`, `source_format`, line and diagnostics. Warnings do not block by default; errors do.
