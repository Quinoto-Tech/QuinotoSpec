---
name: quinotospec-constitution
description: Generate or amend the project constitution with verifiable principles, gates and explicit approval.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.constitution` command delegates here by file.

# Skill: Constitution

Creates `.quinoto-spec/constitution.md` as the source of project principles. The constitution is optional to avoid blocking existing projects, but if active its principles are mandatory for Apply, Review and Archive.

## Parameters

- `PROJECT_NAME`: project name.
- `STACK`: detected or user-confirmed stack.
- `STATUS`: `draft` or `active`; only `active` after explicit approval.
- `AMENDMENT`: optional text to modify an existing constitution.

## Step 0 — Preflight

1. Read `agent-dist/rules/quinotospec-rules.md` and project conventions.
2. Read `.quinoto-spec/discovery/01-stack-profile.md` and, if available, architecture, security and findings.
3. If `.quinoto-spec/constitution.md` already exists, do not overwrite it: generate a diff and request explicit approval.
4. Detect conflicts with TDD, verify-before-done, security, compliance or global rules.

## Step 1 — Define principles

Request or confirm principles for:

- Code quality.
- Testing and evidence.
- UX and accessibility.
- Performance and operational limits.

Allow `N/A — not applicable` with justification. Do not invent coverage, budgets, WCAG or compliance values: use values proposed by the user or `N/A`.

## Step 2 — Generate constitution.md

Use `agent-dist/templates/constitution-template.md` as base.

- Resolve all placeholders or explicitly mark them as pending.
- Keep stable IDs for each principle when possible.
- Include objective, status, owner, date, stack and approval evidence.
- Define how each quality gate is verified.
- Do not include secrets or production values.

## Step 3 — Validate

Before activating the constitution:

1. Check that no placeholders remain unresolved.
2. Check that each principle is verifiable or marked `N/A — not applicable`.
3. Contrast the constitution against global rules and TDD/verify-before-done.
4. Run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` when `.quinoto-spec/` exists.
5. Record the human decision in `.quinoto-spec/approvals/{{APPROVAL_ID}}.json` only after explicit user confirmation. Validate with `python3 -B agent-dist/skills/quinotospec-rules-enforce/rules_enforce.py --root . --profile target --action constitution --check human-approval --require-approval --approval-id {{APPROVAL_ID}} --approval-subject .quinoto-spec/constitution.md --approval-action constitution --json`; do not activate the draft if the gate fails.
6. Record conflicts and require explicit decision; do not silently resolve them.

## Step 4 — Approval and amendments

- Present the complete draft to the user.
- Change `status: active` only after explicit approval.
- For amendments, compare versions, request approval and record the change with `quinotospec-update-changelog`.
- A constitution never overrides legal, security or global rules; it can only add stricter restrictions.

## Consumer gates

- **Apply**: if an active constitution exists, verify compliance before implementing; if missing, warn and allow continuing.
- **Review**: include constitutional compliance in the checklist and report principles, evidence and exceptions.
- **Archive**: if an active constitution exists, verify compliance before moving artifacts.

## Errors

- Unresolved placeholder: return the draft as `draft`.
- Conflict with global rule: stop activation and explain the conflict.
- Amendment without approval: do not write the file.
- Missing constitution: consumers warn but do not break compatibility.

## Output

`.quinoto-spec/constitution.md` in `draft` or `active` state, plus a summary of principles, gates, conflicts and required approval.


## Contract

- The constitution is optional for compatibility.
- If it exists with `active` state, its principles block Apply, Review and Archive when violated.
- It cannot override global, legal, security or TDD/verify-before-done rules.
- Do not invent figures: use confirmed values or `N/A — not applicable`.
- Do not overwrite an existing constitution without diff and explicit approval.

## Flow

1. Read discovery, global rules and existing constitution.
2. Ask about quality, testing, UX and performance; record stack defaults.
3. Generate the draft from `agent-dist/templates/constitution-template.md`.
4. Resolve placeholders and validate that each principle has evidence or `N/A`.
5. Present the draft and request approval before `active`.
6. Record the explicit decision in `.quinoto-spec/approvals/{{APPROVAL_ID}}.json` and validate `human-approval` with `rules_enforce.py --require-approval --approval-id {{APPROVAL_ID}} --approval-subject .quinoto-spec/constitution.md --approval-action constitution`.
7. Record amendments with `quinotospec-update-changelog`.

## Checks

- [ ] No placeholders remain.
- [ ] No conflicts with global rules.
- [ ] Quality gates indicate how to verify them.
- [ ] TDD and verify-before-done remain mandatory.
- [ ] User approval is recorded.
- [ ] `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` passes without errors (when `.quinoto-spec/` exists).
- [ ] The final state is explicitly `draft` or `active`.

## Integration

Consumers must consult this constitution before acting:

- `quinotospec-apply`
- `quinotospec-review`
- `quinotospec-archive`

The absence of the file produces a compatibility warning, not a block.
