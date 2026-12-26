---
name: quinotospec-verify-before-done
description: Use immediately before marking a task as completed to gather fresh evidence and review the DoD.
---

# Skill: QuinotoSpec Verify Before Done

## Iron Law

**Do not assert that a task is completed without fresh evidence from tests, lint, typecheck, applicable acceptance criteria, and a Goldfish pass of the scope.**

## Six-Step Gate

1. **Identify the task**: locate its `canonical_id`, story, and proposal via the contract.
2. **Review DoD**: list each criterion and associate concrete evidence.
3. **Run verifications**: use the stack runner for available tests, lint, and typecheck.
4. **Goldfish gate**: an agent with clean context reads **only** the proposal and tasks and explains the scope; if it cannot, the document fails the gate.
5. **Inspect the diff**: confirm there are no accidental changes, secrets, or archived files.
6. **Decide**: `completed` only if the evidence is fresh and the Goldfish explained the scope; otherwise `blocked` or `in_progress`.

## Required Evidence

```text
Task: TSK-MNEM-suffix-NNN
Criterion 1: <criterion> → <test/command> → OK
Criterion 2: <criterion> → <test/command> → N/A justified
Tests: <command> → <result>
Lint/typecheck: <command> → <result>
Diff: <files reviewed> → no findings
```

## Verifiable Record

Save a JSON record in `.quinoto-spec/evidence/{{TASK_ID}}/verify-before-done.json` with `schema_version`, `task_id`, `recorded_at`, `checks`, `tests`, `lint`, `typecheck`, and `diff`. Each check includes the criterion and an execution block; unavailable commands must use `status: not_applicable` with explicit justification.

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate \
  --root . --kind verify-before-done --task-id {{TASK_ID}} --require --json
```

The validator requires freshness, typed results, and non-empty DoD checks; it does not replace actual command execution.

## Goldfish Gate (BLOCKING)

The agent who wrote the task cannot audit it: it carries the context that produced the gap. Before closing, launch a subagent **without context** with the instruction:

```text
Read only these documents and the files they reference:
  - {{PROPOSAL_PATH}}
  - {{TASKS_PATH}}
Explain in 10 lines what is being built, what is out of scope, and
which acceptance criterion proves it. If something cannot be answered
with those documents, state it explicitly instead of assuming.
```

If the goldfish cannot explain the scope with those documents, **do not answer for it**: add the missing context to the proposal or task, re-run the pass, and only then record the evidence. Save `.quinoto-spec/evidence/{{TASK_ID}}/goldfish.json`:

```json
{
  "schema_version": 1,
  "kind": "goldfish",
  "task_id": "TSK-MNEM-suffix-NNN",
  "recorded_at": "2026-01-31T12:00:00+00:00",
  "fresh_context": true,
  "lenses": ["comprehension"],
  "inputs": [".quinoto-spec/proposals/<slug>/proposal.md", ".quinoto-spec/proposals/<slug>/<US_ID>_tasks.md"],
  "comprehension": {"explained_scope": true, "summary": "<what the goldfish understood>"},
  "verdict": "pass",
  "findings": [{"severity": "warn", "status": "resolved", "detail": "<ambiguity and how it was resolved>"}]
}
```

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate \
  --root . --kind goldfish --task-id {{TASK_ID}} --require --json
```

The validator requires `fresh_context: true`, at least the `comprehension` lens, `explained_scope: true`, verdict `pass`, zero open `blocking` findings, and that each document in `inputs` exists and **has not changed after the review** (if it changed, the review is stale: repeat it).

The Goldfish pass is a blind-spot detection layer: it does not replace tests, human review, or `verify-before-done` evidence.

## Common Failures

| Failure | Action |
|---|---|
| Tests not executed | Run them before continuing. |
| Stale tests | Re-run after the last change. |
| Criterion without test | Add a test or document why it does not apply. |
| Lint not available | Log the omitted command and request confirmation. |
| Goldfish cannot explain scope | Complete the document and repeat the pass; do not approve based on self-confidence. |
| Stale Goldfish evidence | Repeat the review after the last document change. |
| Secrets in diff | Stop, remove, and review scope. |
| Tooling error | Separate environment error from regression. |

## Red Flags

1. "It should work" without execution.
2. Suite run before the last change.
3. Only the new test was run.
4. DoD criteria marked without evidence.
5. `--force` used to hide a failed verification.
6. Known errors excluded from output.
7. Secrets present in logs or diff.
8. `_archived/` files modified.
9. Goldfish "reviewed" by the same agent who wrote the task.

## Rationalizations

| Rationalization | Response |
|---|---|
| "The change is just one line" | One line can break the contract; verify anyway. |
| "The suite already passed before" | Evidence must be fresh. |
| "The test is in CI" | CI does not replace local claim verification. |
| "The error is environmental" | Prove it with the command and state. |
| "There's no time" | Report blocked; do not declare completed. |
| "The reviewer will catch it" | The claim requires locally reproducible evidence. |
| "Force mode is allowed" | Force archives; it does not eliminate evidence. |

## Integration

`quinotospec-mark-done` must run this gate before changing states or moving files, including `goldfish` evidence. `quinotospec-apply` must call it after tests and before the final changelog.

`rules_enforce.py` exposes the same gate as a `goldfish` check (rule 16): with `--require-evidence` it fails if the evidence is missing or does not validate, same as `verify-before-done`.
