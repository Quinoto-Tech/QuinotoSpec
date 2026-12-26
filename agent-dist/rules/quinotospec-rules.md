---
trigger: always_on
---

# Changelog Management
- **ALWAYS** use the `quinotospec-update-changelog` skill to register changes after completing a workflow or important task.
- The canonical format is append-only v2 in `.quinoto-spec/changelog/`; v1 is accepted as a legacy adapter.
- A reversion adds a `revert` entry; it never deletes an existing entry.

# Prefix and ID Management
- When creating proposals, tasks or user stories, adhere **STRICTLY** to the unique prefixes defined in `.quinoto-spec/prefix-registry.md` (format `MNEMONIC-UUID`, e.g. `AUTH-a1b2`).
- Never invent a prefix without registering it first in that table, nor use formats that do not guarantee idempotency.

# Product Agreement Check (BLOCKING)
- **BEFORE** running any proposal creation workflow (e.g. `quinotospec.create-proposal`):
    - Verify the file `.quinoto-spec/discovery/08-product-and-agreements.md`.
    - IF the file contains only original titles/placeholders or is empty → **STOP EXECUTION**.
    - **Notify the user**: "I cannot create the proposal because the Product Agreements (DoR/DoD) have not been defined in `.quinoto-spec/discovery/08-product-and-agreements.md`. Please complete it first."
- Do not ignore this rule even if the user insists, unless an explicit override is used.

# Do Not Overwrite Specification Files
- If a stories file (`user-stories.md`) or tasks file (`*_tasks.md`) already exists, **NEVER overwrite**. Always perform an intelligent merge: add new entries and update those that have changed.

# State Validation Before Archiving
- Before archiving any proposal, user story or task, verify that `**Status:**` in `proposal.md` is `✅ Completed`. If there are incomplete elements, warn the user before proceeding.

# Archive Convention
- **ALWAYS** use the `_archived/` folder for moving archived elements (never the `__` prefix).
- Structure: `.quinoto-spec/proposals/{{SLUG}}/_archived/` for individual files, `.quinoto-spec/proposals/_archived/{{SLUG}}/` for complete proposals.

# Branch Naming Convention
- Branches must always follow the format: `feature/{{TASK_ID}}-description-in-kebab-case`.
- Never create a branch without the `TASK_ID` or `US_ID` at the beginning of the name.

# Critical Configuration Approval
- **NEVER** modify the following configuration files without explicitly stating the changes to the user and obtaining their acceptance:
    - `.quinoto-spec/sprints/base-config.yml`
    - `.quinoto-spec/sprints/sprint-{{ID}}/sprint-config.yml`
    - `.quinoto-spec/*/mjolnir-refactor.yml`
- This rule applies both for initial creation (if it requires user data) and for subsequent modifications.

# Pre-Critical Workflow Validation (BLOCKING)
- **BEFORE** running creation or modification workflows (`create-proposal`, `apply`, `create-tasks`, `create-user-stories`):
    - Run `quinotospec-validate --full` as a precondition.
    - Run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` to verify the artifact contract.
    - If there are errors with BLOCKING severity → **STOP EXECUTION** and report to the user.
    - If there are warnings → Notify the user but allow continuing with confirmation.
- The contract requires canonical IDs `US-MNEM-suffix-NNN` and `TSK-MNEM-suffix-NNN`, explicit task→story relationship, and normalized states.
- Example of BLOCKING error: `08-product-and-agreements.md` empty, unregistered prefix, task without story.
- Example of WARNING: Discovery older than 30 days, incorrect branch naming, legacy format.

# Pre-Refactor Backup (BLOCKING)
- **BEFORE** running `quinotospec.mjolnir-refactor`:
    - Run `python3 -B agent-dist/skills/quinotospec-backup/backup.py create --root . --type full --json`.
    - Verify the result with `backup.py verify --backup BACKUP_ID --json`.
    - The default store is `.quinoto-spec-backups/`, outside `.quinoto-spec/`; never manually copy or delete the source.
    - Confirm with the user before proceeding: "Backup verified {BACKUP_ID}. Continue with the refactor?"
- If creation or verification fails → **STOP EXECUTION**. Do not refactor without a safety net.
- After a successful refactor, keep the backup according to the cleanup policy; deletion requires explicit confirmation.

# Pre-Apply Syntax Validation
- **BEFORE** running `quinotospec.apply`:
    - Run `quinotospec-syntax-validate --type proposal --slug {SLUG}` to validate the proposal.
    - If syntax validation fails → **WARN the user** with the errors found.
    - Only allow continuing if the user explicitly confirms ("Continue despite syntax errors? [y/N]").
- This prevents applying tasks based on malformed proposals that could lead to incorrect implementations.

# Archived File Protection (BLOCKING)
- **NEVER** modify, delete or move files inside `_archived/` folders without:
  1. **Explicit** user confirmation (not implicit).
  2. Documented justification in the changelog with `quinotospec-update-changelog`.
- Archived files are immutable historical records. Altering them breaks traceability.
- If you need to recover an archived file, **copy it** out of `_archived/` instead of moving it.
- Exception: The `quinotospec.archive` workflow can move files TOWARDS `_archived/`, but never modify those already inside.

# Blood-Bond Monitor (Global)
- After completing ANY workflow that modifies code or documentation (apply, fix, tiwaz-rune, heimdallr), run skill `quinotospec-blood-bond-monitor --check-only`:
  - If `should_remind: true` (inactive >=14 days), show a passive reminder with suggestions.
  - If `should_remind: false`, do not show anything.
- This rule applies globally. Individual workflows do NOT need to repeat this block.

# TDD Enforcement (STANDARD)
- This rule is prompt-level; global enforcement is left for future infrastructure work.
- **BEFORE** writing production code, run `quinotospec-tdd` and observe a RED test that fails for the expected reason.
- The mandatory cycle is RED → GREEN → REFACTOR; save the command, output and result of each phase.
- Documentation, configuration or migration changes may use an appropriate deterministic verification, but must justify the exception.
- If the test fails due to scaffolding or environment, fix the scaffolding and repeat RED before implementing.

# Systematic Debugging (STANDARD)
- This rule is prompt-level; it does not replace an executable dispatcher.
- When a test, execution or regression fails, use `quinotospec-debug` before applying a hotfix.
- Reproduce, locate the first incorrect value, formulate a falsifiable hypothesis and register the experiment.
- After three failed hypotheses, stop local patches and review the architecture or contract.

# Verification Before Completion (BLOCKING)
- This rule is prompt-level; the workflow must stop the claim when evidence is missing.
- **BEFORE** changing a task's state or moving it to `_archived/`, run `quinotospec-verify-before-done`.
- Require fresh evidence of tests, lint, typecheck and applicable acceptance criteria.
- Before completing, require a **Goldfish** pass with clean context: an agent without previous thread must explain the scope by reading only the proposal and tasks. Register the result in `.quinoto-spec/evidence/{{TASK_ID}}/goldfish.json` and validate it with `python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate --root . --kind goldfish --task-id {{TASK_ID}} --require --json`.
- If the Goldfish cannot explain the scope, the gap is in the document: complete it and repeat the pass. Never answer for the reviewer or simulate the review with the same context.
- `--force` can only force archiving; it does not eliminate evidence or allow declaring `completed` without verification.
- If a check is missing, leave the task in `in_progress` or `blocked` and report the block.

# Constitutional Compliance (BLOCKING)
- If `.quinoto-spec/constitution.md` exists with `active` state, Apply, Review and Archive must verify each applicable principle before continuing.
- The constitution can only add stricter restrictions; it never overrides global, legal, security, TDD or verify-before-done rules.
- If the constitution is absent, register a compatibility warning; if it is in `draft`, do not treat it as an active gate.
- A constitutional violation blocks the workflow until an approved amendment or explicit user decision is obtained.

# Structured Human Approval (BLOCKING)
- When a rule, critical configuration, constitution change or protected move requires a human decision, register a JSON in `.quinoto-spec/approvals/<APPROVAL_ID>.json` before enabling the gate.
- The registration must include `schema_version`, `approval_id`, `decision`, `subject`, `action`, `requested_by`, `decided_by`, `decided_at`, `rationale` and `scope`.
- `decision` can only be `approved`, `rejected` or `deferred`; only `approved` enables the gate and the dispatcher must verify that `subject` and `action` exactly match the operation.
- An explicit approval in chat, a CLI flag or generic text does not substitute the structured registration when this gate is required.
- The validator is read-only: it does not prove identity or execute commands; an expired, missing, out-of-scope or unapproved approval blocks the operation.
- Use `approval_validate.py` and register the ID, actor, date, scope and justification; never edit an existing approval to reuse it for another operation.
