---
name: quinotospec-apply
description: apply the corresponding task
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.apply` command delegates here by file.

# Skill: Apply

[MASTER INSTRUCTION]
You must execute the technical task specified by the user and document EXACTLY the changes made in the log file.

## Extension hooks

Check `before_apply` and `after_apply` with `extension_manager.py hooks --point <point> --json`. Run only automatic hooks with `--run --yes`; a failure blocks closure and is recorded in evidence.

**Task to perform:**
`{{TASK_ID}}` — {{TASK_DESCRIPTION}}

**Optional isolation options:**
- `USE_WORKTREE`: defaults to `false`; the user can enable it with `--worktree`.
- `WORKTREE_PATH`: optional path, enabled with `--worktree-path`.
- `BASE_REF`: explicit base reference for creating the worktree; do not guess it.
- If `USE_WORKTREE=true`, invoke `quinotospec-worktree` and make all changes, tests, changelog and mark-done inside the resulting worktree.

**MANDATORY Global Context:**
Before making any changes:
1. Run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` and stop the workflow on errors.
2. Consult `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json`; locate the `canonical_id` of `{{TASK_ID}}` and use `story_id` as context, without deriving the story by number.
3. Read the `*_tasks.md` file containing the task, the associated story and the proposal's proposal.md.
4. Read `.quinoto-spec/discovery/` to understand the current state of the project (especially `01-stack-profile.md` to learn the stack, test commands and conventions).
4b. **Active specs**: if `.quinoto-spec/specs/` exists, read the `spec.md` files for the domains affected by the task (according to `Affected Services` in the proposal or the story's domain) and verify that the implementation aligns with the consolidated requirements; if there is a contradiction, stop the Apply and request updating the spec (via delta-specs in the proposal) or an explicit amendment.
4c. **Implementation Readiness (Elephant-Goldfish)**: verify that the task/proposal declare target files, test command and verifiable acceptance criteria. If any are missing and the track is not `quick_fix`, stop the Apply and request completing the DoR (or register the exception in `.quinoto-spec/reviews/{{TASK_ID}}-readiness.md`).
5. **Complexity routing**: run `python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files {N} --services {N} --json`. If the resulting track is `quick_fix`, suggest `/quinotospec.fix`; if it is `simple`, suggest `/quinotospec.quick-dev` instead of this workflow.
6. Ensure this task coherently contributes to the overall architecture.
7. If `.quinoto-spec/constitution.md` exists with `active` state, read its principles and verify the task can comply with them; if it cannot, stop the Apply and request an amendment or explicit decision.

**Execution Instructions:**
1. **Confirmation required**: ask separately whether to create a new branch and whether to use a worktree. Resolve `BRANCH_NAME` and `BASE_REF`; do not invent them.
2. **Constitution Gate**: if `.quinoto-spec/constitution.md` is active, verify each applicable principle before modifying production; if there is a violation, stop the Apply.
2b. **Human Approval Gate**: for critical configuration, archived file recovery or other human decisions, register `.quinoto-spec/approvals/{{APPROVAL_ID}}.json` after explicit confirmation and validate `human-approval` with `rules_enforce.py --require-approval --approval-id {{APPROVAL_ID}} --approval-subject {{SUBJECT}} --approval-action apply`; a conversational confirmation is not enough.
2c. **Specs Gate**: if `.quinoto-spec/specs/` exists for affected domains, verify the task does not contradict consolidated requirements; if the task implies a behavioral change from the active spec, ensure the proposal includes the corresponding `delta-specs/` (ADDED/MODIFIED/REMOVED) or request updating the spec before continuing.
2d. **Readiness Gate**: confirm the task declares target files, test command and verifiable criteria; if not, stop the Apply (except for `quick_fix`) and register the missing element.
3. **Worktree Gate (optional)**: if `USE_WORKTREE=true` and the user confirms, invoke `quinotospec-worktree` with `TASK_ID`, `BRANCH_NAME`, `BASE_REF` and optional `WORKTREE_PATH`. The skill reuses existing isolation or creates a secure one. If the user rejects it, continue in the current checkout.
4. If `USE_WORKTREE=false` and the user confirmed creating a branch, use `quinotospec-generate-github-branch`. If `USE_WORKTREE=true`, do not duplicate branch creation with `git checkout -b`.
5. **Baseline and context**: after creating or reusing a worktree, verify its root, branch and artifact availability; run the test baseline defined by `01-stack-profile.md`. A failed baseline blocks TDD and triggers `quinotospec-debug`.
6. If the change comes from review feedback, first run `quinotospec-receive-review` and apply only verified points.
7. **MANDATORY RED**: for production code, run `quinotospec-tdd`, write the minimal test and record the expected failure before modifying production. Save `.quinoto-spec/evidence/{{TASK_ID}}/tdd.json` and validate with `evidence_validate.py --kind tdd --require --json`.
8. **Minimal GREEN**: implement only the required behavior, run the focused test and confirm it passes.
9. **REFACTOR**: improve the structure without changing behavior and re-run affected tests.
10. If a failure appears after implementing, switch to `quinotospec-debug`; register `.quinoto-spec/evidence/{{TASK_ID}}/debug.json` and validate with `evidence_validate.py --kind debug --require --json` before hotfixing.
11. **Acceptance Criteria Verification (DoD)**: review each criterion defined in the task/story and associate a command or evidence to each one.
12. **Stack quality**: run available tests, lint and typecheck using `01-stack-profile.md`; fix regressions before continuing.
13. Run `quinotospec-verify-before-done`, save `.quinoto-spec/evidence/{{TASK_ID}}/verify-before-done.json` and validate with `evidence_validate.py --kind verify-before-done --require --json`; do not continue to changelog if evidence is not fresh.
14. **Recommended review (optional)**: if a branch was created, suggest `@quinotospec.review` with `TASK_ID={{TASK_ID}}` and `BRANCH_NAME={{BRANCH_NAME}}` before merging.

For documentation, configuration or migration without executable behavior, replace the RED gate with an equivalent deterministic validation and document the exception. Do not implement in the original checkout after activating a worktree.

**Documentation Instructions (Changelog):**
Once changes are applied, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Task: {{TASK_ID}} — {{TASK_DESCRIPTION}}
- **Summary**:
  - List of modified files with the following format for each:
    - `relative/path/to/file` — [created | modified | deleted] — reason for the change
  - Technical summary of the implemented solution.
  - Acceptance criteria status (DoD): ✅ met / ⚠️ documented exceptions.

**MANDATORY Final Instruction (Mark Done):**
Once completed and the changelog is documented, you MUST run the `quinotospec-mark-done` skill passing:
- `TASK_ID`: the ID of the completed task.
This will update the state of the task, story and corresponding proposal.

IMPORTANT: The documentation and mark-done steps are MANDATORY. Do not finish execution without completing them.

---

## Conflict Resolution

If during implementation you detect conflicts with existing code:

### Merge Conflict
1. **Do NOT force** implementation over existing code
2. Identify the conflict: "File X has implementation incompatible with the task"
3. Options to present to the user:
   - **Preserve existing**: Do not apply changes that overwrite existing code
   - **Manual merge**: Show the differences and ask for line-by-line decision
   - **Create new task**: If the conflict requires prior refactoring, suggest creating an unblocking task
4. Document the conflict in the changelog

### Architecture Conflict
If the task contradicts the architecture documented in `03-architecture.md`:
1. **STOP** the implementation
2. Report: "The task requires changing {component} which according to the current architecture is {pattern}. Update the architecture or adapt the task?"
3. Wait for user decision before continuing

---

## Automatic Rollback

If tests fail after implementing changes:

1. **Try automatic correction** (maximum 2 attempts):
   - If the failure is clear (typo, missing import), try to fix it directly.
2. **If the failure persists**, run skill `quinotospec-rollback`:
   - The skill reverts changes, documents the error, and reports to the user.
   - Do NOT mark the task as completed.
   - Suggest creating a debugging task.

---

## Next Task Suggestion

After completing a task and running `quinotospec-mark-done`, you MUST search for and suggest the next task to execute:

1. **Read the normalized contract**: use `contract.py inspect --root . --json` and locate the `story_id` relationship of `{{TASK_ID}}`.
2. **Find the next task**:
   - Go through the tasks in the `*_tasks.md` file in `canonical_id` order.
   - A task is ready if its normalized state is `pending` and all its dependencies are `completed`.
   - The first task meeting these conditions is the next one.

3. **Formulate the suggestion**:
   - If there is a next task: *"Would you like to continue with task `{{NEXT_TASK_ID}}` — {{NEXT_TASK_TITLE}}?"*
   - If there are no more tasks in that story: *"There are no more pending tasks in this story. Would you like to continue with another user story from the proposal?"*
   - If all tasks in the proposal are complete: *"Congratulations! All tasks in proposal '{{PROPOSAL_SLUG}}' have been completed."*

**Note**: If the task file does not exist or the next task cannot be determined, skip this suggestion silently.


## Complexity routing

Before implementing, run `python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files {N} --services {N} --json`. If the resulting track is `quick_fix`, suggest `/quinotospec.fix`; if it is `simple`, suggest `/quinotospec.quick-dev` instead of this workflow.

**Task to perform:**
`{{TASK_ID}}` — {{TASK_DESCRIPTION}}

**Optional isolation options:**
- `USE_WORKTREE`: defaults to `false`; the user can enable it with `--worktree`.
- `WORKTREE_PATH`: optional path, enabled with `--worktree-path`.
- `BASE_REF`: explicit base reference for creating the worktree; do not guess it.
- If `USE_WORKTREE=true`, invoke `quinotospec-worktree` and make all changes, tests, changelog and mark-done inside the resulting worktree.

**MANDATORY Global Context:**
Before making any changes:
1. Run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` and stop the workflow on errors.
2. Consult `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json`; locate the `canonical_id` of `{{TASK_ID}}` and use `story_id` as context, without deriving the story by number.
3. Read the `*_tasks.md` file containing the task, the associated story and the proposal's proposal.md.
4. Read `.quinoto-spec/discovery/` to understand the current state of the project (especially `01-stack-profile.md` to learn the stack, test commands and conventions).
4b. **Active specs**: if `.quinoto-spec/specs/` exists, read the `spec.md` files for affected domains and verify that the implementation aligns with the consolidated requirements; if there is a contradiction, stop the Apply and request updating the spec (via delta-specs) or an explicit amendment.
4c. **Implementation Readiness (Elephant-Goldfish)**: verify that the task/proposal declare target files, test command and verifiable acceptance criteria. If any are missing and the track is not `quick_fix`, stop the Apply and request completing the DoR (or register the exception in `.quinoto-spec/reviews/{{TASK_ID}}-readiness.md`).
5. Ensure this task coherently contributes to the overall architecture.
6. If `.quinoto-spec/constitution.md` exists with `active` state, read its principles and verify the task can comply with them; if it cannot, stop the Apply and request an amendment or explicit decision.

**Execution Instructions:**
1. **Confirmation required**: ask separately whether to create a new branch and whether to use a worktree. Resolve `BRANCH_NAME` and `BASE_REF`; do not invent them.
2. **Constitution Gate**: if `.quinoto-spec/constitution.md` is active, verify each applicable principle before modifying production; if there is a violation, stop the Apply.
2c. **Specs Gate**: if `.quinoto-spec/specs/` exists for affected domains, verify the task does not contradict consolidated requirements; if the task implies a behavioral change from the active spec, ensure the proposal includes the corresponding `delta-specs/` (ADDED/MODIFIED/REMOVED) or request updating the spec before continuing.
2d. **Readiness Gate**: confirm the task declares target files, test command and verifiable criteria; if not, stop the Apply (except for `quick_fix`) and register the missing element.
2b. **Human Approval Gate**: for critical configuration, archived file recovery or other human decisions, register `.quinoto-spec/approvals/{{APPROVAL_ID}}.json` after explicit confirmation and validate `human-approval` with `rules_enforce.py --require-approval --approval-id {{APPROVAL_ID}} --approval-subject {{SUBJECT}} --approval-action apply`; a conversational confirmation is not enough.
3. **Worktree Gate (optional)**: if `USE_WORKTREE=true` and the user confirms, invoke `quinotospec-worktree` with `TASK_ID`, `BRANCH_NAME`, `BASE_REF` and optional `WORKTREE_PATH`. The skill reuses existing isolation or creates a secure one. If the user rejects it, continue in the current checkout.
4. If `USE_WORKTREE=false` and the user confirmed creating a branch, use `quinotospec-generate-github-branch`. If `USE_WORKTREE=true`, do not duplicate branch creation with `git checkout -b`.
5. **Baseline and context**: after creating or reusing a worktree, verify its root, branch and artifact availability; run the test baseline defined by `01-stack-profile.md`. A failed baseline blocks TDD and triggers `quinotospec-debug`.
6. If the change comes from review feedback, first run `quinotospec-receive-review` and apply only verified points.
7. **MANDATORY RED**: for production code, run `quinotospec-tdd`, write the minimal test and record the expected failure before modifying production. Save `.quinoto-spec/evidence/{{TASK_ID}}/tdd.json` and validate with `evidence_validate.py --kind tdd --require --json`.
8. **Minimal GREEN**: implement only the required behavior, run the focused test and confirm it passes.
9. **REFACTOR**: improve the structure without changing behavior and re-run affected tests.
10. If a failure appears after implementing, switch to `quinotospec-debug`; register `.quinoto-spec/evidence/{{TASK_ID}}/debug.json` and validate with `evidence_validate.py --kind debug --require --json` before hotfixing.
11. **Acceptance Criteria Verification (DoD)**: review each criterion defined in the task/story and associate a command or evidence to each one.
12. **Stack quality**: run available tests, lint and typecheck using `01-stack-profile.md`; fix regressions before continuing.
13. Run `quinotospec-verify-before-done`, save `.quinoto-spec/evidence/{{TASK_ID}}/verify-before-done.json` and validate with `evidence_validate.py --kind verify-before-done --require --json`; do not continue to changelog if evidence is not fresh.
14. **Recommended review (optional)**: if a branch was created, suggest `@quinotospec.review` with `TASK_ID={{TASK_ID}}` and `BRANCH_NAME={{BRANCH_NAME}}` before merging.

For documentation, configuration or migration without executable behavior, replace the RED gate with an equivalent deterministic validation and document the exception. Do not implement in the original checkout after activating a worktree.

**Documentation Instructions (Changelog):**
Once changes are applied, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Task: {{TASK_ID}} — {{TASK_DESCRIPTION}}
- **Summary**:
  - List of modified files with the following format for each:
    - `relative/path/to/file` — [created | modified | deleted] — reason for the change
  - Technical summary of the implemented solution.
  - Acceptance criteria status (DoD): ✅ met / ⚠️ documented exceptions.

**MANDATORY Final Instruction (Mark Done):**
Once completed and the changelog is documented, you MUST run the `quinotospec-mark-done` skill passing:
- `TASK_ID`: the ID of the completed task.
This will update the state of the task, story and corresponding proposal.

IMPORTANT: The documentation and mark-done steps are MANDATORY. Do not finish execution without completing them.

---
