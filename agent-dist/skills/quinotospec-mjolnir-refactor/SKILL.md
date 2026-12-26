---
name: quinotospec-mjolnir-refactor
description: Workflow to generate a "Mjolnir" Refactor Proposal that rewrites entire modules on demand.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.mjolnir-refactor` command delegates here by file.

# Skill: Mjolnir Refactor

Workflow to generate a "Mjolnir" Refactor Proposal that rewrites entire modules on demand. This workflow uses the standard QuinotoSpec proposals system (`.quinoto-spec/proposals/{slug}/`) instead of a parallel structure.

## Required data to run the workflow

The workflow must be invoked with the following data. **If any is missing, stop the process and ask the user before continuing.**

- **name**: Name of the module to be refactored. Used as the proposal slug (kebab-case).
- **problem**: Description of the reason for refactoring the module.
- **expected_result**: What result is expected to be achieved through the refactoring.
- **additional_details**: Other relevant information (libraries, formats, technologies, constraints, etc.).

---

## Step 1 — Context initialization

Generate the file `.quinoto-spec/proposals/{SLUG}/mjolnir-refactor.yml` with the following exact schema:

```yaml
name: ""
problem: ""
expected_result: ""
additional_details: ""
last_step_completed: 0
```

Fill in the fields with the provided data. The `last_step_completed` field will be used to resume the flow if it fails at any point.

> **⚠️ Human verification required**: Ask the user for confirmation before proceeding to step 2. The user may edit the `.yml` before approving.

After confirmation, register the decision in `.quinoto-spec/approvals/{{APPROVAL_ID}}.json` and validate the `human-approval` gate for the subject `.quinoto-spec/proposals/{{SLUG}}/mjolnir-refactor.yml` and action `mjolnir-refactor` before continuing.

Once confirmed, run `quinotospec-update-changelog`:
- **Title**: Mjolnir Init: {name}
- **Summary**: Context file generated at `.quinoto-spec/{name}/mjolnir-refactor.yml`.

---

## Step 2 — Module Discovery + Impact Map

> Update `last_step_completed: 1` in the `.yml` when starting this step. If it fails, the process can be resumed from here.

1. **Pre-discovery impact map**: Before analyzing the module, identify which other modules, files, or services in the project **import or depend on** the module being refactored. Document this map in `.quinoto-spec/proposals/{SLUG}/00-impact-map.md`.
2. Perform a complete discovery of the current module using the files in `.quinoto-spec/proposals/{SLUG}/` as context.
3. The discovery must include the definition of DoR/DoD specific to this refactor (do not leave `08-product-and-agreements.md` empty).

Once completed, run `quinotospec-update-changelog`:
- **Title**: Mjolnir Discovery: {name}
- **Summary**: Discovery for module '{name}' generated in `.quinoto-spec/{name}/`. Impact map documented.

---

## Step 3 — Technical Proposal Generation

> Update `last_step_completed: 2` in the `.yml` when starting this step.

1. Re-read the file `.quinoto-spec/proposals/{SLUG}/mjolnir-refactor.yml` in case the user made changes since step 1.
2. Run the `quinotospec.create-proposal` workflow with `PROPOSAL_DESCRIPTION` based on `{problem}: {expected_result}`. The proposal is created in `.quinoto-spec/proposals/{SLUG}/` using the standard QuinotoSpec system.

Once completed, run `quinotospec-update-changelog`:
- **Title**: Mjolnir Proposal: {name}
- **Summary**: Technical refactor proposal generated for module '{name}'.

---

## Step 4 — User Story Generation

> Update `last_step_completed: 3` in the `.yml` when starting this step.

Run the `quinotospec.create-user-stories` workflow on the proposal generated in step 3 (`.quinoto-spec/proposals/{SLUG}/`), thus completing the standard cycle: proposal → stories → ready for `create-tasks`.

Once completed, run `quinotospec-update-changelog`:
- **Title**: Mjolnir User Stories: {name}
- **Summary**: User stories generated for the refactor of module '{name}'.

---

## Resumption Instruction

If the process was interrupted, read the `last_step_completed` field from the file `.quinoto-spec/proposals/{SLUG}/mjolnir-refactor.yml` to know which step to continue from. Do not repeat already completed steps.
