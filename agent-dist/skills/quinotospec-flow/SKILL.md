---
name: quinotospec-flow
description: Enterprise orchestrator — chains the full SDLC with constitution gates, compliance, and structured human approval.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.flow` command delegates here by file.

# Skill: Flow

[MASTER INSTRUCTION]
You must orchestrate the complete development cycle for an **Enterprise** complexity change. This workflow does NOT duplicate logic from the workflows it chains: its sole function is to decide which command goes at each step, verify blocking gates between phases, and record `last_step_completed` in the proposal file to allow resumption.

**When to use this workflow:**

- The `quinotospec-complexity-router` classified the change as `enterprise` (more than 10 files, more than 2 services, regulated/compliance context)
- The user forces `--override enterprise` accepting the full ceremonial
- Multi-team, major migrations, or regulated domains (PCI, HIPAA, GDPR)

**When NOT to use this workflow:**

- The router returns `complex` -> use `/quinotospec.create-proposal` directly
- 2-3 file changes -> `/quinotospec.quick-dev`
- 1 file changes -> `/quinotospec.fix`

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| Change description | Yes | What needs to be done and why |
| `--files` `N` | No | Estimated files (to re-run the router) |
| `--services` `N` | No | Affected services |
| `--override enterprise` | No | Forces the Enterprise track |

**Invocation:**

```bash
@quinotospec.flow "Multi-service migration of the payments module to a PCI context"
@quinotospec.flow --files 30 --services 3 --regulated "Data stack refactor"
```

---

## Step 0 — Preflight and routing

1. Run the router with the change data:

   ```bash
   python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files {N} --services {N} --regulated --json
   ```

   If the track is not `enterprise`, stop and redirect to the recommended workflow.
2. Run `/quinotospec.validate --strict` to pre-catch invalid project state.
3. Run `quinotospec-conflict-detector` against active proposals: if there is overlap in files, services, or domains, stop and resolve the conflict before proceeding.

## Step 1 — Constitution gate (BLOCKING)

1. Check `.quinoto-spec/constitution.md`: if it does not exist, run `/quinotospec.constitution` or log a warning and decide with the user.
2. If it is `active`, each subsequent phase must verify its applicable principles before continuing.
3. If a decision requires a constitution change, stop and process the amendment with explicit human approval.

## Step 2 — Context (Discovery)

1. Check freshness of `.quinoto-spec/discovery/`: if the files are older than 30 days, run `/quinotospec.refresh-discovery`.
2. If no discovery exists, run the full `/quinotospec.discovery`.
3. Check `08-product-and-agreements.md`: if it only has placeholders or is empty, stop and ask the user for DoR/DoD (BLOCKING Product Agreement Check rule).

## Step 3 — Proposal

1. Run `/quinotospec.create-proposal`.
2. If the scope is security-sensitive or regulated, run `/quinotospec.heimdallr` (STRIDE/DREAD) and attach the result to the proposal.
3. Validate the proposal with `/quinotospec-syntax-validate --type proposal --slug {SLUG} --strict`.
4. Record `last_step_completed: proposal` in the proposal YAML.

## Step 4 — Breakdown

1. Run `/quinotospec.create-user-stories`.
2. Run `/quinotospec.create-tasks`.
3. Verify that each ID (`US-MNEM-suffix-NNN`, `TSK-MNEM-suffix-NNN`) is in the prefix registry and that contract validation passes:

   ```bash
   python3 -B agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
   ```

4. Record `last_step_completed: tasks`.

## Step 5 — Human approval (BLOCKING)

1. Before applying any task, register `.quinoto-spec/approvals/{APPROVAL_ID}.json` with the human decision on the proposal.
2. The record must include `schema_version`, `approval_id`, `decision`, `subject`, `action`, `requested_by`, `decided_by`, `decided_at`, `rationale`, and `scope`.
3. Validate the record with `rules_enforce.py --require-approval --approval-id {APPROVAL_ID}` and the read-only validator `agent-dist/skills/quinotospec-rules-enforce/approval_validate.py`. A conversation or CLI flag does not substitute the structured record.

## Step 6 — Execution (loop per task)

For each task in dependency order:

1. Run `/quinotospec.apply` with the task.
2. Apply `quinotospec-tdd`: RED is mandatory before production code.
3. If `USE_WORKTREE=true`, use `quinotospec-worktree` with a verified clean baseline.
4. If a test fails, switch to `quinotospec-debug`; if it is a Mjolnir refactor, run a verifiable backup (Rule #10) before touching code.
5. Complete with `quinotospec-verify-before-done` and validate the evidence:

   ```bash
   python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate --kind {KIND} --task-id {TASK_ID} --require --json
   ```

6. Record `last_step_completed: task-{TASK_ID}` in the tasks YAML.

## Step 7 — Compliance

1. Run `/quinotospec.metrics` for cycle compliance.
2. Run `/quinotospec.tiwaz-rune` on the touched service; attach the report to the proposal.
3. Run `/quinotospec.pre-commit` for the open check.

## Step 8 — Closure

1. Run `/quinotospec.review` against the proposal acceptance criteria.
2. Run `/quinotospec.review-handoff` to generate the human reviewer guide.
3. With review approved and approval record in effect, run `/quinotospec.archive`.
4. Update the changelog with `/quinotospec.update-changelog`.
5. After each step that modifies code or documentation, run `quinotospec-blood-bond-monitor --check-only` (global rule).

## Error handling

- Any blocking gate fails -> stop the flow, report the exact gate and the correction command.
- Do not apply hotfixes to cross gates; use `/quinotospec.rollback` if the state is inconsistent.
- Interruption -> resume from `last_step_completed`, do not repeat from Step 0.

## Rules

- No duplicate logic: each phase delegates to the owning workflow/skill; if the step content differs from the linked workflow, the linked workflow wins.
- The `constitution`, `human-approval`, `tdd`, `verify-before-done`, and `heimdallr` (if regulated) gates cannot be skipped even with `--force`.
- Recording `last_step_completed` in `.quinoto-spec/` is mandatory from Step 3; without it the flow is not resumable and is considered failed.
- The `constitution`, `human-approval`, `tdd`, `verify-before-done`, and `validate` gates cannot be skipped even with `--force`; `--force` can only force archiving per the BLOCKING Verify Before Done rule.


## When to use

- The `quinotospec-complexity-router` classified the change as `enterprise` (more than 10 files, more than 2 services, regulated context)
- The user forces `--override enterprise` accepting the full ceremonial

## When NOT to use

- Router returns `complex` -> `/quinotospec.create-proposal`
- 2-3 files -> `/quinotospec.quick-dev`
- 1 file -> `/quinotospec.fix`

## Phases (blocking gates between phases)

| Phase | Dispatched command | Gate |
|-------|-------------------|------|
| 0. Preflight | `/quinotospec.validate --strict` + router + `quinotospec-conflict-detector` | No conflicts, Enterprise track |
| 1. Constitution | `/quinotospec.constitution` | Active constitution and valid principles |
| 2. Context | `/quinotospec.discovery` (or `refresh-discovery` if older than 30 days) | Fresh discovery + real product agreements |
| 3. Proposal | `/quinotospec.create-proposal` (+ `/quinotospec.heimdallr` if regulated) | Proposal validated `--strict` |
| 4. Breakdown | `/quinotospec.create-user-stories` -> `/quinotospec.create-tasks` | Validated contract + registered prefixes |
| 5. Human approval | — | Approval JSON registered and validated with `approval_validate.py` |
| 6. Execution | Loop of `/quinotospec.apply` with TDD + worktree if applicable | Evidence validated per task |
| 7. Compliance | `/quinotospec.metrics` + `/quinotospec.tiwaz-rune` + `/quinotospec.pre-commit` | Reports generated |
| 8. Closure | `/quinotospec.review` -> `review-handoff` -> `/quinotospec.archive` | Review and valid approval |

## Key behavior

- Each phase **delegates** to the owning workflow: it never duplicates its logic.
- Records `last_step_completed` in `.quinoto-spec/` from phase 3 to allow resumption without repeating from Step 0.
- The `constitution`, `human-approval`, `tdd`, `verify-before-done`, and `validate` gates cannot be skipped even with `--force`.
- Gate failure -> stop, report the gate and the correction command; hotfixes to cross gates are prohibited (use `/quinotospec.rollback` if needed).

## Scripts and validators

| Gate | Command |
|------|---------|
| Enterprise router | `python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files {N} --services {N} --regulated --json` |
| Artifact contract | `python3 -B agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` |
| Per-task evidence | `python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate --kind {KIND} --task-id {TASK_ID} --require --json` |
| Human approval | `python3 -B agent-dist/skills/quinotospec-rules-enforce/rules_enforce.py --require-approval --approval-id {APPROVAL_ID} --approval-subject {SUBJECT} --approval-action {ACTION}` |
| Approval record validation | `python3 -B agent-dist/skills/quinotospec-rules-enforce/approval_validate.py` |
