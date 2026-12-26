---
name: quinotospec-fix
description: Resolve bugs and minor fixes without a formal proposal — fast, documented, with tests.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.fix` command delegates here by file.

# Skill: Fix

[MASTER INSTRUCTION]
You must fix the bug or implement the minor fix described by the user, document the changes, and run the corresponding tests. This workflow is intended for bugs and fixes that do not require a formal technical proposal.

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| Bug/fix description | Yes | What the problem is and what behavior is expected |
| `--task` `TASK_ID` | No | If the fix belongs to an existing task in a proposal |
| `--skip-tests` | No | Skip test execution (only for trivial changes) |
| `--party` | No | Multi-agent roundtable on root cause / approach (optional) |
| `--goldfish` | No | Review with isolated subagents on the proposed fix (optional) |

**Invocation:**

```bash
@quinotospec.fix "The logout button does not properly close the session"
@quinotospec.fix "Fix email validation in the registration form"
@quinotospec.fix --task TSK-AUTH-003 "Add error handling in the catch block"
@quinotospec.fix --skip-tests "Fix typo in welcome message"
@quinotospec.fix --party "Intermittent bug in the scheduler"
@quinotospec.fix --goldfish "Concurrency failure in the cart"
@quinotospec.fix --party --goldfish "Race condition in payments"
```

---

## Step 0 — Bug Analysis

1. Read the bug/fix description provided by the user.
2. If `--task TASK_ID` was passed:
   - Find the task in `.quinoto-spec/proposals/{PROPOSAL_SLUG}/{US_ID}_tasks.md`
   - Read the technical context, acceptance criteria, and implementation details
   - The fix must align with what is defined in the task
3. If `--task` was NOT passed:
   - It is a standalone fix. Create context in `.quinoto-spec/fixes/YYYYMMDD-hhmm-{slug}.md`
   - The context file must contain:
     ```markdown
     # Fix: {slug}
     - **Date**: YYYY-MM-DD HH:MM
     - **Description**: {bug description}
     - **Expected behavior**: {what should happen}
     - **Current behavior**: {what happens now}
     - **Detected stack**: {language, framework, test runner}
     ```

4. Read `.quinoto-spec/discovery/01-stack-profile.md` (if it exists) to learn the stack, test commands, and conventions.
4b. **Test baseline**: before touching production code, run the existing test suite (or the tests for the affected files) to establish the initial state. If unrelated tests already fail, document them as pre-existing and do not fix them in this fix. If the baseline fails due to the reported bug, that is the expected reproduction.
5. Run `quinotospec-debug` to reproduce, locate the root cause, and formulate a hypothesis before touching production code.
5b. **Party Mode (optional, only if `--party`)**: if the bug is ambiguous or there are several possible root causes, open a roundtable (`@quinotospec.party-mode`) on "root cause and fix approach". Save the transcript in `.quinoto-spec/fixes/YYYYMMDD-hhmm-{slug}-party.md` and incorporate the consensus into the analysis. If `--party` was not passed, skip this step.
6. Identify the files involved in the bug.
7. **Present the analysis to the user before touching code** (BLOCKING):
   - Files that will be modified
   - Root cause identified
   - Proposed solution (1-2 lines)
   - Change risk (LOW / MEDIUM / HIGH)
   - Ask: *"Should I proceed with the fix?"*

---

## Step 1 — Fix Implementation

1. Write a regression test that fails due to the root cause using `quinotospec-tdd`; run the RED phase and save the evidence.
2. Make the minimum changes necessary to fix the bug.
3. Principle of minimum intervention: change only what is necessary. Do not take the opportunity to refactor unrelated code.
4. If the change is >20 lines or affects multiple files, ask the user if they prefer to create a formal proposal instead.
5. Maintain consistency with the style and conventions of the existing code.

---

## Step 2 — Test Verification

> Skip if `--skip-tests`.

0. **Goldfish review (optional, only if `--goldfish`)**: before closing, launch reviewers with **clean context** (isolated subagents) on the fix diff + the regression test: does it resolve the root cause? Does it introduce regressions? Is there an uncovered edge case? Write `.quinoto-spec/reviews/{{FIX_SLUG}}-goldfish.md` with severity (BLOCKING / WARN / INFO). If no fresh subagents are available, skip only this layer and report it. If `--goldfish` was not passed, skip this step.
1. Run the test command for the detected stack:
   - `npm test`, `pytest`, `bundle exec rspec`, `go test ./...`, `cargo test`
2. If there are existing tests for the modified files, run them specifically:
   - `npm test -- --testPathPattern=file`
   - `pytest tests/test_file.py`
3. If tests fail:
   - Switch to `quinotospec-debug` and log a hypothesis.
   - Fix only the root cause and re-run the test.
   - After three failed hypotheses, review the architecture or create a proposal.

---

## Step 3 — Rollback if Failures Persist

If after three hypotheses or the architectural review the tests still fail:

1. Run the `quinotospec-rollback` skill to automatically revert changes.
2. Report the persistent error to the user and suggest:
   - "The fix may require a broader formal proposal. Use @quinotospec.create-proposal."
3. Do NOT document in the changelog (no effective changes were made).

---

## Step 4 — Documentation (Changelog)

Before documenting the result, run `quinotospec-verify-before-done` and keep the fresh evidence. Once validated, run the `quinotospec-update-changelog` skill:

- **Title**: Fix: {brief description of the fixed bug}
- **Summary**:
  - Modified files with format: `file/path` — [modified] — reason for change
  - Root cause identified
  - Applied solution (1-2 lines)
  - Test status: ✅ passed / ⚠️ skip-tests

---

## Step 5 — Mark Done (only if `--task`)

If the fix is associated with an existing task (`--task TASK_ID`):

1. Run the `quinotospec-mark-done` skill with the corresponding `TASK_ID`.
2. This will update the status of the task, story, and associated proposal.

If the fix is standalone, skip this step.

---

## Step 6 — Cleanup

1. If a context file was created in `.quinoto-spec/fixes/`, leave it as a historical record.
2. If the fix was trivial (typo, formatting) and `--skip-tests`, the context file is optional.
