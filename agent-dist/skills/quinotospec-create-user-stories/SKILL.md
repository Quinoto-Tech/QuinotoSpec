---
name: quinotospec-create-user-stories
description: Generate user stories based on an existing proposal
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.create-user-stories` command delegates here by file.

# Skill: Create User Stories

This workflow generates user stories derived from an existing technical proposal.
It requires the proposal (`proposal.md`) to have already been created.

## Output language

All generated content (story titles, descriptions, acceptance criteria, tables) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

## Extension hooks

Consult `before_user_stories` and `after_user_stories` with `extension_manager.py hooks --point <point> --json`. Run automatic hooks only with `--run --yes` and record their results.

**Required Parameter:**
- `PROPOSAL_SLUG`: The name of the proposal folder (e.g. `refactor-proposal-workflows`).

**Instructions:**
1. Read the file `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/proposal.md`.
2. **Prior validation**: Verify that the proposal's `**Status:**` is NOT `Archived`. If it is, notify the user and stop the process.
3. **Role inference**: Identify the roles involved from the proposal content and `01-stack-profile.md` in discovery (e.g. user, admin, system, operator). Use them in stories instead of generic `[role]`.
4. **Number of stories**: Generate one story for each functionality or substantial change in the proposal. Order them according to the phases of the **Implementation Plan** defined in the proposal.
5. **Smart merge**: If `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/user-stories.md` already exists, **do not overwrite**. Review existing stories and perform a merge: add only new stories and update those that have changed.
6. Before writing, validate the proposal contract:
   ```bash
   python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
   ```
   If the prefix, date or status are not recoverable, stop the workflow.
7. Generate the file in `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/user-stories.md` using `agent-dist/templates/user-stories-template.md`:
     - **Title**: User Stories ({{PROPOSAL_NAME}}).
     - Table with columns: ID, User Story, Acceptance Criteria, Priority, Estimation, Service.
     - **IDs**: Use canonical IDs `US-{{PREFIX}}-001`; `{{PREFIX}}` preserves the mnemonic and full suffix.
     - **Status**: Do not add a status column; it is derived from associated tasks.
     - **Priority**: `P1` (high) / `P2` (medium) / `P3` (low), based on phase and relevance in the proposal.
     - **Estimation**: T-shirt size (`XS` / `S` / `M` / `L` / `XL`) based on the estimated complexity of the story.
     - **Service**: The sub-project or service where this story is implemented, inferred from `**Affected Services:**` in `proposal.md`. If the story applies to all services, use `all`.
     - **Canonical template**:
       ```markdown
       # User Stories ({{PROPOSAL_NAME}})

       **Proposal ID:** {{PROPOSAL_ID}}
       **Prefix:** {{PREFIX}}
       **Status:** proposed

       | ID | User Story | Acceptance Criteria | Priority | Estimation | Service |
       |---|---|---|---|---|---|
       | US-{{PREFIX}}-001 | As a **[role]**, I want **[action]**, so that **[benefit]**. | - [ ] Verifiable criterion 1<br>- [ ] Verifiable criterion 2 | P1 | M | auth-service |
       ```

**MANDATORY Final Instruction (Changelog):**
Once completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: User Stories Generated: {{PROPOSAL_NAME}}
- **Summary**: Generated user stories for the proposal '{{PROPOSAL_NAME}}' in .quinoto-spec/proposals/{{PROPOSAL_SLUG}}/
