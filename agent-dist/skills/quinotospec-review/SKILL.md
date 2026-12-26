---
name: quinotospec-review
description: Reviews a branch or PR against the acceptance criteria of the task and corresponding proposal
---

# Skill: Review

> **Execution source of truth:** `agent-dist/workflows/quinotospec.review.md`. This skill is the invocable version; if you add steps to the workflow, synchronize them here.

This skill guides the agent in performing a technical code review before merging, validating against the criteria defined in the specification.

## Output language

All review report content (findings, severity descriptions, recommendations, summary) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

## Extension hooks

Check `before_review` and `after_review` with `extension_manager.py hooks --point <point> --json`. Run automatic hooks only with `--run --yes` and attach their results to the report.

## Required Parameters
- `TASK_ID`: The technical task ID associated with the branch (e.g., `TSK-AUTH-001`).
- `BRANCH_NAME`: The branch name to review (e.g., `feature/TSK-AUTH-001-add-login`).

## Optional flags
- `--goldfish [lenses]`: activates Goldfish review with isolated subagents (Comprehension, Design Critic, Zoom Out, Implementation Readiness). Default **disabled**, same as `--party`. If passed without lenses, uses the 4 defaults.
- `--playwright`: activates visual review of the proposal in the local UI.
- `--playwright-backend auto|app|mcp`: forces the backend.
- `--install-playwright`: authorizes installing Playwright app + Chromium after confirmation.
- `--install-playwright-mcp`: authorizes configuring Playwright MCP.
- `--no-install-prompt`: if Playwright is missing, skip without asking.
- `--require-playwright`: if Playwright is missing, fail instead of skip.

**Instructions:**

1. **Review context**:
    - Read the task file corresponding to `{{TASK_ID}}` at `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/{{US_ID}}_tasks.md`.
    - Read the proposal at `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/proposal.md`, especially the **Acceptance Criteria (DoD)** and **Detailed Technical Specification** sections.
    - Read `01-stack-profile.md` to know the project's code standards.
    - If `.quinoto-spec/constitution.md` exists with `active` status, read its principles and gates; if absent, record a compatibility warning.

2. **Branch analysis**:
    - Get the branch diff against the base branch:
      ```bash
      git diff main...{{BRANCH_NAME}}
      ```
    - List modified files:
      ```bash
      git diff --name-only main...{{BRANCH_NAME}}
      ```

2b. **Goldfish review (optional, only if `--goldfish`) — Elephant-Goldfish practice**:
    If `--goldfish` wasn't passed, skip this step. If passed, launch reviewers with **clean context** (isolated subagents) that DON'T share this thread:
    - **Comprehension**: is the proposal/task self-contained?
    - **Design Critic**: design flaws, hidden dependencies, failure modes.
    - **Zoom Out**: simplicity, YAGNI, reuse of existing infrastructure.
    - **Implementation Readiness**: concrete routes/files/signatures/tests.
    Consolidate deduplicated findings in `.quinoto-spec/reviews/{{TASK_ID}}-goldfish.md` with severity (BLOCKING / WARN / INFO).
    If fresh subagents can't be created, stop the Goldfish review and report the limit; don't simulate the review (the rest of the review can continue without Goldfish).

2c. **Playwright visual review (optional, only if `--playwright`)**:
    If `--playwright` wasn't passed, skip this step. If passed:

    1. Run `python3 -B agent-dist/skills/quinotospec-review/playwright_doctor.py --root . --check --json`.
    2. Run `python3 -B agent-dist/skills/quinotospec-review/playwright_review.py --root . --proposal {{PROPOSAL_SLUG}} --task-id {{TASK_ID}} --json`.
    3. If it returns `action_required`, ask whether to install app, configure MCP, or skip. Don't install without confirmation; `--yes` doesn't authorize installations.
    4. If it returns `skipped`, continue with standard review and record the decision.
    5. If it returns `pass` or `warn`, attach `.quinoto-spec/reviews/{{PROPOSAL_SLUG}}-playwright.md`.
    6. If it returns `fail`, treat as BLOCKING.
    7. If the backend is `mcp`, use the IDE's MCP tools and don't simulate results; if it requires restart, stop and request it.

3. **Review checklist**:
    Validate each of the following points and document the result (✅ / ❌ / ⚠️):

    - [ ] **Acceptance Criteria (DoD)**: Is each criterion defined in the task covered by the code?
    - [ ] **Test coverage**: Were tests added for the new logic? Do they pass correctly?
    - [ ] **Stack conventions**: Does the code follow patterns detected in `01-stack-profile.md`?
    - [ ] **Declared files**: Do the modified files match those declared in the task's "Files to Modify" column?
    - [ ] **No regressions**: Does the full test suite pass without errors?
    - [ ] **Constitutional compliance**: if the constitution is active, does each applicable principle have evidence or an approved exception?
    - [ ] **Goldfish review** *(only if `--goldfish`)*: does `.quinoto-spec/reviews/{{TASK_ID}}-goldfish.md` exist and have no unresolved BLOCKING findings?
    - [ ] **Playwright visual review** *(only if `--playwright`)*: does `.quinoto-spec/reviews/{{PROPOSAL_SLUG}}-playwright.md` exist and the result is `pass`, `warn`, or `skipped` with recorded decision?
    - [ ] **No obvious technical debt**: Are there no unresolved TODOs, console.logs, or commented code that shouldn't be there?

4. **Received feedback**:
    - If a person, external reviewer, or bot sends comments, invoke `quinotospec-receive-review`.
    - Verify the feedback before accepting it; don't implement changes directly from this workflow.
    - If the response is correct, apply the changes via `quinotospec-apply` and preserve its gates.
    - If the feedback violates YAGNI, lacks context, or breaks functionality, respond with technical push back.
    - Acknowledge corrected feedback with `Fixed. [Brief description]`, without performative agreement.

5. **Review result**:
    - If all points are ✅ → the branch is ready to merge. Notify the user.
    - If there are ❌ or ⚠️ → generate a detailed report of points to correct before merging.

**MANDATORY Final Instruction (Changelog):**
Once the review is completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Code Review: {{TASK_ID}}
- **Summary**: Reviewed branch '{{BRANCH_NAME}}'. Result: [Approved / Requires Changes]. Pending points: [list if applicable].
