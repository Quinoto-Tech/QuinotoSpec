---
name: quinotospec-rules-enforce
description: Executes and enforces the rules defined in quinotospec-rules.md. Stops workflows that violate rules.
---

# Skill: Quinotospec Rules Enforce

Use this skill to verify rule compliance before executing critical actions. Format validation, IDs, states, and changelog are delegated to `quinotospec-contract`; this skill coordinates rules and classifies their severities.

## Rules to Verify

### 1. Changelog - Always update

- **Verification**: Run `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json`.
- **Check**: Is the latest entry older than 24h or is there no changelog source?
- **Action if fails**: Warn that the changelog needs to be updated

### 2. Prefix Registry - Don't invent prefixes

- **Verification**: Read `.quinoto-spec/prefix-registry.md`
- **Check**: Does the prefix already exist in the table?
- **Action if fails**: Stop and request prefix registration first

### 3. Product Agreement Check (BLOCKING)

- **Verification**: Read `.quinoto-spec/discovery/08-product-and-agreements.md`
- **Check**: Does it have content beyond headers?
- **Action if fails**: **STOP** execution - can't proceed without DoR/DoD

### 4. Don't Overwrite Specs

- **Verification**: When writing to `user-stories.md` or `*_tasks.md` files
- **Check**: Does the file already exist?
- **Action if fails**: Use smart merge, never overwrite

### 5. State Validation Before Archiving

- **Verification**: When running the archive workflow
- **Check**: Is the status in proposal.md `✅ Completed`?
- **Action if fails**: Warn before proceeding

### 6. Archiving Convention

- **Verification**: When moving files to `_archived/`
- **Check**: Does the `_archived/` folder exist?
- **Action if fails**: Create the folder before moving

### 7. Branch Naming Convention

- **Verification**: When creating branches
- **Check**: Does the branch follow `feature/{{ID}}-description`?
- **Action if fails**: Correct the name before creating

### 8. Critical Config Approval

- **Verification**: When modifying configuration files
- **Check**: Is it one of the protected files?
- **Action if fails**: Ask for explicit user confirmation

### 9-17. Engineering Gates and Constitution

- Run the canonical contract before rules 9-12.
- Verify `_archived/` protection, refactor preflight, and Blood-Bond monitor according to the running workflow.
- For production code, require RED from `quinotospec-tdd` before implementing.
- On failures, require `quinotospec-debug` before a hotfix.
- Before changing states, require `quinotospec-verify-before-done` with fresh evidence.
- If `constitution.md` exists and is active, verify compliance on Apply, Review, and Archive.
- Don't declare a rule as executable if you only did a manual prompt read.

## Executable dispatcher

Use the read-only entrypoint for observable gates:

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/rules_enforce.py \
  --root . --profile target --action preflight --mode strict --check all --json
```

Available flags: `--root`, `--profile package|target`, `--action`, `--mode strict|warning`, `--check`, `--path`, `--branch`, `--approved-critical`, `--write-mode`, `--evidence-dir`, `--task-id`, `--require-evidence`, `--approval-dir`, `--approval-id`, `--approval-subject`, `--approval-action`, `--require-approval`, `--approval-max-age`, and `--json`.

The dispatcher delegates IDs, states, prefixes, and changelog to the canonical contract. It doesn't create files, doesn't run the stack, and doesn't modify the project. Rules without verifiable evidence or depending on human approval are reported as `deferred`, never as `pass`.

For technical evidence use `--check tdd,debug,verify-before-done --require-evidence --task-id {{TASK_ID}} --evidence-dir .quinoto-spec/evidence`. The dispatcher delegates structure/freshness validation to `evidence_validate.py`; it doesn't turn an absent record into a pass.

For a human decision use `--check human-approval --require-approval --approval-id {{APPROVAL_ID}} --approval-subject {{SUBJECT}} --approval-action {{ACTION}} --approval-dir .quinoto-spec/approvals`. The dispatcher delegates validation to `approval_validate.py`; only an `approved`, fresh, and exactly scoped record enables the gate. `--approved-critical` is kept for compatibility with the legacy check and doesn't substitute a record when `human-approval` is required.

Minimum expected record in `.quinoto-spec/approvals/{{APPROVAL_ID}}.json`:

```json
{
  "schema_version": 1,
  "approval_id": "APR-BASE-a1b2-001",
  "decision": "approved",
  "subject": ".quinoto-spec/sprints/base-config.yml",
  "action": "apply",
  "requested_by": "developer",
  "decided_by": "owner",
  "decided_at": "2026-09-24T20:00:00+00:00",
  "rationale": "Reviewed and explicitly approved for this scope.",
  "scope": "single configuration change"
}
```

## Behavior

- **Strict mode** (default): fails on blocking violations and warnings
- **Warning mode**: reports warnings without blocking
- Stable JSON: `passed`, `blocking`, `checks`, `violations`, and `deferred`
- Code `0`: no applicable violations; `1`: violation; `2`: operational error

## Quick usage

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/rules_enforce.py \
  --root . --profile target --action preflight --mode strict \
  --check changelog,prefix,product-agreement --json
```
