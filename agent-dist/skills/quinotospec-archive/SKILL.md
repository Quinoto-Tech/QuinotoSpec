---
name: quinotospec-archive
description: Archives proposals, user stories or task plans
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.archive` command delegates here by file.

# Skill: Archive

This workflow allows archiving technical specification elements that have been completed to clean up the workspace.

## Extension hooks

Check `before_archive` and `after_archive` with `extension_manager.py hooks --point <point> --json`. Do not move artifacts if an automatic hook fails; it requires `--run --yes` and evidence of the result.

### Objectives:
- **Complete proposal**: Archive the entire folder of a proposal.
- **User Stories**: Archive the `user-stories.md` file of a proposal.
- **Tasks**: Archive a specific task file (e.g. `US-XXX-001_tasks.md`).

**Element to archive:** `{{TARGET}}` (can be a proposal slug, a specific file or a pattern)

### Execution Instructions:

1. **Prior validation (MANDATORY)**:
    - Run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict`; if it fails, stop the archiving.
    - Read `proposal.md` and verify that `**Status:**` is `✅ Completed` or equivalent to Done.
    - If there are incomplete user stories or tasks (`[ ]` in task files), **warn the user** and stop the process unless they explicitly confirm to continue.
      - Generate a quick summary: how many stories and tasks the element contained, how many completed vs pending. Document this in the changelog.
      - If `.quinoto-spec/constitution.md` exists with `active` state, verify constitutional compliance before archiving; if it doesn't exist, register a compatibility warning.

2. **Delta Specs Merge** (only if the proposal has `delta-specs/`):

   If the target is a proposal and the `delta-specs/` directory exists within it:

   1. **For each domain in `delta-specs/`:**
      - Determine target file: `.quinoto-spec/specs/{{domain}}/spec.md`
      - If the target file does NOT exist:
        - Create directory `.quinoto-spec/specs/{{domain}}/`
        - Create `spec.md` with header `# Spec: {{domain}}` and section `## Current Requirements`

   2. **Process ADDED Requirements:**
      - Read each `### Requirement: {{name}}` from the `ADDED Requirements` section in `delta-specs/{{domain}}/spec.md`
      - For each one, append to the end of `.quinoto-spec/specs/{{domain}}/spec.md` with `---` separator before the block

   3. **Process MODIFIED Requirements:**
      - Read each `### Requirement: {{name}}` from the `MODIFIED Requirements` section
      - Search for the `### Requirement: {{name}}` block in the target spec (exact name match)
      - If found: replace the complete block (from `### Requirement:` to the next `###` or `---` or EOF)
      - If NOT found: warn `⚠️ Requirement '{{name}}' not found in specs/{{domain}}/spec.md. Add as ADDED?`

   4. **Process REMOVED Requirements:**
      - Search for the `### Requirement: {{name}}` block in the target spec
      - If found: delete the complete block
      - If NOT found: warn `⚠️ Requirement '{{name}}' not found — possibly already removed`

   5. **Process RENAMED Requirements:**
      - Search for `{{OLD_NAME}}` in the target spec
      - If found: rename to `{{NEW_NAME}}`
      - If NOT found: warn

   6. **Post-merge validation:**
      - Verify there are no duplicate requirements in the target spec
      - Show summary: `Specs merged: {{N}} added, {{M}} modified, {{R}} removed, {{X}} renamed in {{D}} domains`
      - If there are warnings, show them before continuing

3. **If the target is a Proposal (Folder):**
    - Locate `.quinoto-spec/proposals/{{TARGET}}/`.
    - Update the `**Status:**` field in `proposal.md` to `🔴 Archived`.
    - Move the complete folder to `.quinoto-spec/proposals/_archived/{{TARGET}}/`.
    - In `.quinoto-spec/prefix-registry.md`, move the row of the corresponding prefix to an `## Archived` section at the end of the table (create it if it doesn't exist).

4. **If the target is a File (Stories or Tasks):**
    - Locate the file within its proposal (e.g. `.quinoto-spec/proposals/{{SLUG}}/{{TARGET}}`)
    - Move the file to `.quinoto-spec/proposals/{{SLUG}}/_archived/{{TARGET}}`
    - Example: `user-stories.md` → `_archived/user-stories.md`.

5. **Internal reference verification**:
    - Search for mentions of `{{TARGET}}` or the prefix used in other active files of `.quinoto-spec/`.
    - If you find references, add a note in those files indicating: `> ⚠️ This element was archived. See: .quinoto-spec/proposals/_archived/{{TARGET}}`.

**MANDATORY Final Instruction (Changelog):**
Once the action is completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Element Archived: {{TARGET}}
- **Summary**: Archived '{{TARGET}}' in `.quinoto-spec/proposals/_archived/`. Archived content: [N stories, N tasks — X completed, Y pending].
