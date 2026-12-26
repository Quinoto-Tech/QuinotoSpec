---
name: quinotospec-review-handoff
description: Generates a code review guide for the human reviewer when a proposal is completed, consolidating proposal, stories, tasks, evidence, changelog, and git changes into a single file
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.review-handoff` command delegates here by file.

# Skill: Review Handoff

This workflow runs when a proposal is completed (all its tasks have run) and **before** `/quinotospec.archive`. It generates a self-contained file — `CODE_REVIEW_GUIDE.md` — that serves as a guide for the person doing the code review, consolidating all the scattered context from `.quinoto-spec/` and git history into a single document.

## Output language

All review handoff content must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

> ⚠️ Cycle order: `apply` → `mark-done` → **`review-handoff`** (this workflow) → human code review (feedback via `quinotospec-receive-review`) → `archive`.

Difference from `/quinotospec.review`: that workflow has **the agent** review **a task/branch** against its criteria. This workflow doesn't review code: it **prepares the ground** for **a human** to review **the complete proposal** with all necessary context.

## Extension hooks

Check `before_review_handoff` and `after_review_handoff` with `extension_manager.py hooks --point <point> --json`. Run automatic hooks only with `--run --yes` and attach their results to the guide.

**Required Parameters:**
- `PROPOSAL_SLUG`: The slug of the completed proposal (e.g., `2026-09-24-add-login`).

**Flags:**

| Flag | Description |
|------|-------------|
| `--force` | Generates the guide even if there are pending tasks; the gap is documented in the completeness section |
| `--full-diff` | Includes the full diff inline in the git section (default: only `--stat` and `--name-status`) |
| `--output PATH` | Writes an additional copy of the guide at PATH (e.g., repo root to hand to the reviewer) |
| `--archived` | Looks for the proposal in `.quinoto-spec/proposals/_archived/{{PROPOSAL_SLUG}}/` |

## Execution Instructions

### Step 1 — Locate the proposal and validate completeness (MANDATORY)

1. Locate the proposal at `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/`; if it doesn't exist and `--archived` was passed, look in `.quinoto-spec/proposals/_archived/{{PROPOSAL_SLUG}}/`. If it doesn't exist in any location, notify the user and stop.
2. Retrieve the **Prefix** and **Creation Date** from `proposal.md`.
3. Run `python3 -B agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json` and filter the proposal's tasks by prefix.
4. **Completeness gate**:
   - If there are `pending`, `blocked`, or `in_progress` tasks → show the count and list of pending ones. Generate the guide **only with `--force`**, documenting the gap in section 1 of the guide; without `--force`, stop and suggest `/quinotospec.apply {{NEXT_TASK_ID}}`.
5. **Evidence per task**: verify `.quinoto-spec/evidence/{{TASK_ID}}/` for each task. A task without evidence generates `⚠️` in the guide (warning, not blocking).
6. **Context warnings** (recorded in the guide, don't block):
   - Stale discovery: `01-stack-profile.md` older than 30 days.
   - `.quinoto-spec/constitution.md` with `active` status → read its principles for the review checklist; if absent → compatibility warning.

### Step 2 — Collect context

Read the proposal artifacts (in its folder **and in its `_archived/` subfolder** — `mark-done` moves completed files there):

- `proposal.md` → title, status, priority, complexity, affected services, executive summary, scope (includes / doesn't include), risks, success criteria.
- `user-stories.md` → stories with their acceptance criteria.
- `*_tasks.md` → task table: ID, title, **Declared Files to Modify**, dependencies, status.
- `.quinoto-spec/evidence/{{TASK_ID}}/` → what was verified per task (verify-before-done, tests, lint).
- `delta-specs/*/spec.md` (if exists) → ADDED / MODIFIED / REMOVED / RENAMED requirements.
- `.quinoto-spec/discovery/01-stack-profile.md` → stack test / lint / typecheck commands.
- Proposal changelog: `python3 -B agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json` filtered by prefix.

### Step 3 — Analyze git changes

1. Identify proposal branches by naming convention:
   ```bash
   git branch --list '*{{PREFIX}}*'
   ```
   (patterns `feature/TSK-{{PREFIX}}-*` and `bugfix/TSK-{{PREFIX}}-*`).
2. Determine the base branch (`main` or the repo's default branch).
3. For each branch (or commit range if already merged):
   ```bash
   git log --oneline {{BASE}}..{{HEAD}}
   git diff --name-status {{BASE}}..{{HEAD}}
   git diff --stat {{BASE}}..{{HEAD}}
   ```
4. **Map task → commits**: associate each commit/branch to its `{{TASK_ID}}` (by branch name or ID mention in the message). Tasks without identifiable commits are marked `⚠️ unmapped` in the guide.
5. Compare **declared vs actual files**: the files in the "Files to Modify" column of each task against `--name-status`. Declare `⚠️` for any actual file that wasn't declared.
6. Fallback if no branches with the prefix exist: `git log --since="{{CREATION_DATE}}" --oneline --name-only` filtered by files declared in tasks.

### Step 4 — Generate the guide

Write `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/CODE_REVIEW_GUIDE.md` with the structure from Step 5. If `--output {{PATH}}` was passed, write an additional copy there.

**Generation rules:**
- The guide is **self-contained**: the reviewer understands the change without opening `.quinoto-spec/` (source paths are cited for deeper dives).
- Cite exact paths (`file` and `file:line` when applicable); never generic paragraphs.
- Mark each verifiable item as ✅ verified / ⚠️ warned / ❌ missing; **never invent status**.
- With `--full-diff` embed the full `git diff`; by default only statistics + the exact commands to reproduce the inspection.

### Step 5 — Guide structure (template)

````markdown
# Code Review Guide — {{PROPOSAL_TITLE}}

> Generated by `quinotospec.review-handoff` on {{DATE}}.
> Proposal: `{{PROPOSAL_SLUG}}` | Prefix: `{{PREFIX}}` | Status: {{STATUS}} | Priority: {{PRIORITY}} | Complexity: {{COMPLEXITY}}

## 1. Summary for the reviewer

- **Problem**: {{1-2 lines on the problem motivating the proposal}}
- **Implemented solution**: {{1-2 lines on the approach}}
- **Affected Services/Domains**: {{service list}}
- **Scope**: includes {{...}} — doesn't include {{...}}
- **Completeness**: {{N}}/{{TOTAL}} tasks completed.{{ If generated with --force: " Generated with --force: {{PENDING}} tasks missing — review with extra care: {{list}}."}}

{{Detected warnings: stale discovery, absent constitution, missing evidence per task, unmapped branches.}}

## 2. User Stories and acceptance criteria

| Story | Acceptance Criterion | How to verify |
|-------|------------------------|------------------|
| {{US_ID}} — {{title}} | {{criterion}} | {{command / file / concrete scenario}} |

## 3. Executed tasks

| Task | Title | Declared files | Deps | Status | Evidence |
|-------|--------|--------------------|------|--------|-----------|
| {{TSK_ID}} | {{title}} | {{files}} | {{dependencies}} | {{status}} | `.quinoto-spec/evidence/{{TSK_ID}}/` |

## 4. Git Changes

**Base branch**: {{BASE}} | **Branches**: {{branch list}}

**Commits ({{N}})**:
{{git log --oneline base..head}}

**Files**: {{N}} modified, {{N}} new, {{N}} deleted
{{git diff --stat base..head}}

**Task → commits mapping**:

| Task | Commits | Actual vs declared files |
|-------|---------|-------------------------------|
| {{TSK_ID}} | {{commits or "unmapped"}} | {{match / extra: {{list}}}} |

**Commands to reproduce the inspection**:
```bash
git diff --stat {{BASE}}..{{HEAD}}
git diff {{BASE}}..{{HEAD}} -- {{FILE}}
```

## 5. Changelog history (prefix {{PREFIX}})

| Date | Entry | Time saved |
|-------|---------|-----------------|
| {{date}} | {{entry title}} | {{time}} |

## 6. Verification evidence

| Task | Registered evidence | Verified |
|-------|----------------------|------------|
| {{TSK_ID}} | {{evidence kinds}} | ✅ / ⚠️ no evidence |

## 7. Requirements delta (if applicable)

{{By domain: N ADDED, M MODIFIED, R REMOVED in delta-specs/{{domain}}/spec.md — cite requirement names.}}

## 8. How to verify the change

{{Stack commands from 01-stack-profile.md: full test suite, focused tests by file, lint, typecheck.}}

## 9. Review checklist (mark the result)

- [ ] **Acceptance criteria**: each story criterion is covered by the code
- [ ] **Tests**: there are tests for the new logic and they pass
- [ ] **Stack conventions**: the code follows patterns from `01-stack-profile.md`
- [ ] **Declared vs actual files**: no extra files or declared files untouched
- [ ] **No regressions**: the full suite passes
- [ ] **Constitutional compliance**: {{if constitution is active: each applicable principle has evidence or approved exception}}
- [ ] **No obvious technical debt**: no unresolved TODOs, debug logs, or commented code that shouldn't be there
- [ ] **Basic security**: inputs validated, no hardcoded secrets, new endpoints with auth
- [ ] **Performance**: touched critical paths don't degrade (if applicable)

## 10. Risks and sensitive areas

- **Critical services touched**: {{list}}
- **Breaking changes**: {{schema / API / contracts}}
- **Most modified files**: {{top 3 by change frequency}}
- **Risks declared in the proposal**: {{risk/probability/impact/mitigation table}}

## 11. How to report feedback

- Suggested format: `{{TSK_ID}} — finding — severity (blocking / minor / question)`.
- The agent processes feedback with `quinotospec-receive-review` (READ → UNDERSTAND → VERIFY → EVALUATE → RESPOND → IMPLEMENT): verifies before implementing, without performative agreement, and applies changes via `quinotospec-apply` preserving its gates.
- If a finding violates YAGNI, lacks context, or breaks functionality, respond with technical push back.

---
*Sources: proposal.md, user-stories.md, *_tasks.md, `.quinoto-spec/evidence/`, `.quinoto-spec/changelog/`, git.*
````

### Step 6 — Closure

1. Report to the user: guide path, generated sections, detected warnings (⚠️), and mapping pending items.
2. Suggested next steps:
   - Hand `CODE_REVIEW_GUIDE.md` (or the `--output` copy) to the human reviewer.
   - Upon receiving their feedback → `quinotospec-receive-review`.
   - After resolving feedback → `/quinotospec.archive {{PROPOSAL_SLUG}}`.

**MANDATORY Final Instruction (Changelog):**
Once the action is completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Review Handoff Generated: {{PROPOSAL_SLUG}}
- **Summary**: Generated code review guide for proposal '{{PROPOSAL_SLUG}}' in `CODE_REVIEW_GUIDE.md`. Completeness: {{N}}/{{TOTAL}} tasks. Warnings: [list if applicable].

## Error Handling

- Non-existent proposal → notify and list available slugs (`ls .quinoto-spec/proposals/`).
- Pending tasks without `--force` → stop and suggest `/quinotospec.apply {{NEXT_TASK_ID}}`.
- Repo without git history or prefix branches → generate the guide with date-based fallback and mark section 4 as `⚠️ limited git inspection`.
- Task without evidence → `⚠️` in sections 3 and 6; doesn't block generation.
- Existing `CODE_REVIEW_GUIDE.md` → overwrite and notify (regenerable by design).

## Examples

```
@quinotospec.review-handoff 2026-09-24-add-login
@quinotospec.review-handoff 2026-09-24-add-login --output ./CODE_REVIEW.md
@quinotospec.review-handoff 2026-09-24-add-login --full-diff
@quinotospec.review-handoff 2026-08-01-refactor-api --archived
@quinotospec.review-handoff 2026-09-24-add-login --force
```


## Required Parameters

- `PROPOSAL_SLUG`: The slug of the completed proposal (e.g., `2026-09-24-add-login`).

**Flags:**

| Flag | Description |
|------|-------------|
| `--force` | Generates the guide even if there are pending tasks; the gap is documented in the completeness section |
| `--full-diff` | Includes the full diff inline in the git section (default: only `--stat` and `--name-status`) |
| `--output PATH` | Writes an additional copy of the guide at PATH (e.g., repo root to hand to the reviewer) |
| `--archived` | Looks for the proposal in `.quinoto-spec/proposals/_archived/{{PROPOSAL_SLUG}}/` |

**Instructions:**

1. **Locate the proposal and validate completeness (MANDATORY)**:
    - Locate the proposal at `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/`; if it doesn't exist and `--archived` was passed, look in `.quinoto-spec/proposals/_archived/{{PROPOSAL_SLUG}}/`. If it doesn't exist, notify the user and stop.
    - Retrieve the **Prefix** and **Creation Date** from `proposal.md`.
    - Run `python3 -B agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json` and filter the proposal's tasks by prefix.
    - **Completeness gate**: if there are `pending`, `blocked`, or `in_progress` tasks → show the count and list; generate the guide **only with `--force`** (documenting the gap); without `--force`, stop and suggest `/quinotospec.apply {{NEXT_TASK_ID}}`.
    - **Evidence per task**: verify `.quinoto-spec/evidence/{{TASK_ID}}/`; a task without evidence generates `⚠️` in the guide (warning, not blocking).
    - **Context warnings** (recorded in the guide, don't block): stale discovery (>30 days), absent constitution (if `active`, read its principles for the checklist).

2. **Collect context** (in the proposal folder **and in its `_archived/`** — `mark-done` moves completed files there):
    - `proposal.md` → title, status, priority, complexity, affected services, summary, scope, risks, success criteria.
    - `user-stories.md` → stories with their acceptance criteria.
    - `*_tasks.md` → task table: ID, title, **Files to Modify**, dependencies, status.
    - `.quinoto-spec/evidence/{{TASK_ID}}/` → what was verified per task.
    - `delta-specs/*/spec.md` (if exists) → ADDED / MODIFIED / REMOVED / RENAMED requirements.
    - `.quinoto-spec/discovery/01-stack-profile.md` → test / lint / typecheck commands.
    - Proposal changelog: `python3 -B agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json` filtered by prefix.

3. **Analyze git changes**:
    - Identify branches by convention (`git branch --list '*{{PREFIX}}*'`; patterns `feature/TSK-{{PREFIX}}-*` / `bugfix/TSK-{{PREFIX}}-*`).
    - Determine the base branch (`main` or default branch).
    - Per branch: `git log --oneline`, `git diff --name-status`, `git diff --stat` (range `{{BASE}}..{{HEAD}}`).
    - **Map task → commits** by branch name or ID mention in the message; no mapping → `⚠️`.
    - Compare **declared vs actual files**; mark `⚠️` any undeclared actual file.
    - Fallback without prefix branches: `git log --since="{{CREATION_DATE}}" --oneline --name-only` filtered by declared files.

4. **Generate the guide** `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/CODE_REVIEW_GUIDE.md` (extra copy if `--output`):
    - Self-contained: the reviewer understands the change without opening `.quinoto-spec/`.
    - Cite exact paths; never generic paragraphs.
    - Mark each verifiable item as ✅ verified / ⚠️ warned / ❌ missing; **never invent status**.
    - Structure (11 sections): summary for the reviewer · user stories and criteria · executed tasks table · git changes (commits, files, task→commits mapping, commands to reproduce) · changelog history · verification evidence · requirements delta · how to verify the change · **review checklist** (criteria, tests, conventions, declared vs actual files, regressions, constitution, technical debt, security, performance) · risks and sensitive areas · how to report feedback (`quinotospec-receive-review` flow).
    - `--full-diff` embeds the full diff; by default statistics + commands.

5. **Closure**:
    - Report: guide path, sections, ⚠️ warnings, and mapping pending items.
    - Next steps: hand the guide to the reviewer → feedback via `quinotospec-receive-review` → `/quinotospec.archive {{PROPOSAL_SLUG}}`.

**MANDATORY Final Instruction (Changelog):**
Once the action is completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Review Handoff Generated: {{PROPOSAL_SLUG}}
- **Summary**: Generated code review guide for proposal '{{PROPOSAL_SLUG}}' in `CODE_REVIEW_GUIDE.md`. Completeness: {{N}}/{{TOTAL}} tasks. Warnings: [list if applicable].
