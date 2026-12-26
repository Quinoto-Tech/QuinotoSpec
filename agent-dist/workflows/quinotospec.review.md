---
description: Reviews a branch or PR against the acceptance criteria of the task and the corresponding proposal
---

# Workflow: Review

This workflow guides the agent through a technical code review before merging, validating against the criteria defined in the specification.

## Extension hooks

Check `before_review` and `after_review` with `extension_manager.py hooks --point <point> --json`. Run automatic hooks only with `--run --yes` and attach their results to the report.

**Required Parameters:**
- `TASK_ID`: The ID of the technical task associated with the branch (e.g. `TSK-AUTH-001`).
- `BRANCH_NAME`: The name of the branch to review (e.g. `feature/TSK-AUTH-001-add-login`).

**Optional flags:**
- `--goldfish [lenses]`: activates the Goldfish review with isolated subagents (Comprehension, Design Critic, Zoom Out, Implementation Readiness). **Disabled** by default, same as `--party`. If passed without lenses, uses all 4 by default.
- `--playwright`: activates visual review of the proposal in the local UI. Uses `auto` backend by default (app then MCP).
- `--playwright-backend auto|app|mcp`: forces the backend.
- `--install-playwright`: authorizes installing Playwright app + Chromium after confirmation.
- `--install-playwright-mcp`: authorizes configuring Playwright MCP in the IDE.
- `--no-install-prompt`: if Playwright is missing, skip visual review without asking.
- `--require-playwright`: if Playwright is missing, fail instead of skipping.

**Instructions:**

1. **Review context**:
    - Read the task file corresponding to `{{TASK_ID}}` in `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/{{US_ID}}_tasks.md`.
    - Read the proposal in `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/proposal.md`, especially the **Acceptance Criteria (DoD)** and **Detailed Technical Specification** sections.
    - Read `01-stack-profile.md` to understand the project's code standards.
    - If `.quinoto-spec/constitution.md` exists with `active` state, read its principles and gates; if absent, log a compatibility warning.

2. **Branch analysis**:
    - Get the branch diff against the base branch:
      ```bash
      git diff main...{{BRANCH_NAME}}
      ```
    - List the modified files:
      ```bash
      git diff --name-only main...{{BRANCH_NAME}}
      ```

2b. **Goldfish review (optional, only if `--goldfish`) — Elephant-Goldfish practice**:
    If `--goldfish` was not passed, **skip this step**. If it was passed, launch reviewers with **clean context** (isolated subagents) that do NOT share this thread or prior reasoning:
    - **Comprehension**: Is the proposal/task self-contained or does it assume unwritten context?
    - **Design Critic**: Design flaws, hidden dependencies, failure modes, bottlenecks.
    - **Zoom Out**: Simplicity, YAGNI, and reuse of existing infrastructure.
    - **Implementation Readiness**: Concrete and verifiable paths/files/signatures/tests.
    Consolidate deduplicated findings in `.quinoto-spec/reviews/{{TASK_ID}}-goldfish.md` with severity (BLOCKING / WARN / INFO).
    If the IDE cannot create fresh subagents, **stop the Goldfish review** and report the limit; do not simulate the review with the same context (the rest of the review can continue without Goldfish).

2c. **Playwright visual review (optional, only if `--playwright`)**:
    If `--playwright` was not passed, **skip this step**. If it was passed:

    1. Run the doctor:
       ```bash
       python3 -B agent-dist/skills/quinotospec-review/playwright_doctor.py --root . --check --json
       ```
    2. Run the visual review:
       ```bash
       python3 -B agent-dist/skills/quinotospec-review/playwright_review.py \
         --root . --proposal {{PROPOSAL_SLUG}} --task-id {{TASK_ID}} --json
       ```
    3. If the result is `action_required` (missing Playwright), **ask the user**:
       - install Playwright app (`--install-playwright`),
       - configure Playwright MCP (`--install-playwright-mcp`),
       - skip the visual review (`--no-install-prompt`).
       Do not install anything without confirmation. `--yes` does not authorize installations.
    4. If the result is `skipped`, continue with the standard review and log the decision.
    5. If the result is `pass` or `warn`, attach `.quinoto-spec/reviews/{{PROPOSAL_SLUG}}-playwright.md`.
    6. If the result is `fail`, treat it as **BLOCKING**: console errors, `pageerror`, non-200 HTTP, broken Mermaid or failed requests prevent approving the review.
    7. If the backend is `mcp`, use the IDE's Playwright MCP tools and save evidence in `.quinoto-spec/reviews/`. If the IDE requests a restart, stop and ask for it; do not simulate results.

3. **Review checklist**:
    Validate each of the following points and document the result (✅ / ❌ / ⚠️):

    - [ ] **Acceptance Criteria (DoD)**: Is each criterion defined in the task covered by the code?
    - [ ] **Test coverage**: Were tests added for the new logic? Do they pass correctly?
    - [ ] **Stack conventions**: Does the code follow the patterns detected in `01-stack-profile.md`?
    - [ ] **Declared files**: Do the modified files match those declared in the "Files to Modify" column of the task?
    - [ ] **No regressions**: Does the full test suite pass without errors?
    - [ ] **Constitutional compliance**: if the constitution is active, does each applicable principle have evidence or an approved exception?
    - [ ] **Goldfish review** *(only if `--goldfish`)*: Does `.quinoto-spec/reviews/{{TASK_ID}}-goldfish.md` exist and are there no unresolved BLOCKING findings?
    - [ ] **Playwright visual review** *(only if `--playwright`)*: Does `.quinoto-spec/reviews/{{PROPOSAL_SLUG}}-playwright.md` exist and is the result `pass`, `warn` or `skipped` with a recorded decision?
    - [ ] **No obvious tech debt**: Are there no unresolved TODOs, console.logs, or commented-out code that shouldn't be there?

4. **Received feedback**:
    - If a person, external reviewer or bot sends comments, invoke `quinotospec-receive-review`.
    - Verify the feedback before accepting it; do not implement changes directly from this workflow.
    - If the feedback is correct, apply the changes via `quinotospec-apply` and preserve its gates.
    - If the feedback violates YAGNI, lacks context or breaks functionality, respond with technical pushback.
    - Acknowledge corrected feedback with `Fixed. [Brief description]`, without performative agreement.

5. **Review result**:
    - If all points are ✅ → the branch is ready to merge. Notify the user.
    - If there are ❌ or ⚠️ → generate a detailed report of the points to fix before merging.

**MANDATORY Final Instruction (Changelog):**
Once the review is complete, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Code Review: {{TASK_ID}}
- **Summary**: Reviewed branch '{{BRANCH_NAME}}'. Result: [Approved / Requires Changes]. Pending items: [list if applicable].
