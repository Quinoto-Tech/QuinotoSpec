---
name: quinotospec-distribute
description: Distributes tasks from a centralized proposal to the corresponding sub-projects based on the Service field
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.distribute` command delegates here by file.

# Skill: Distribute

This workflow takes a centralized proposal (normally generated from a `stack-discovery` or `create-proposal`) and distributes its artifacts to the `.quinoto-spec/` of each affected sub-project.

**Required Parameters:**
- `PROPOSAL_SLUG`: The slug of the centralized proposal to distribute (e.g. `stack-standardization`).
- `SPRINT_ID`: The ID of the sprint the tasks belong to (e.g. `1`).

---

## Step 1 — Read the sprint plan and proposal

1. Read `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/sprint-plan.md` to identify which tasks from the `{{PROPOSAL_SLUG}}` proposal have been assigned to this sprint and which **Component** (sub-project) they belong to.
2. Read `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/proposal.md` and extract:
    - `**Affected Services:**` → list of target sub-projects.
3. Read `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/user-stories.md` and group user stories by the column matching **Component** (or `Service`).
4. Read all `*_tasks.md` files from the proposal and group tasks by their **Component** (or `Service`) column, filtering only those present in `sprint-plan.md`.

---

## Step 2 — Validate target sub-projects

For each service in `Affected Services`:
- Verify the sub-project folder exists at the root.
- Verify it has `.quinoto-spec/` (if not, create it).
- If a listed service does not exist as a folder → notify the user and skip that service.

---

## Step 3 — Distribute artifacts by service

For each target sub-project, create the following structure inside `<service>/.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/proposals/{{PROPOSAL_SLUG}}/`:

### Files to distribute (literal copy)

These files are distributed **without modification**, making direct copy-paste from the original:

- `proposal.md` → literal copy of `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/proposal.md`
- `user-stories.md` → literal copy of `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/user-stories.md`
- `all_tasks.md` → literal copy of `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/all_tasks.md` (if it exists)
- Each `*_tasks.md` file → literal copy of `.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/{{US_ID}}_tasks.md`

**Important**: Do NOT filter content. Do NOT modify anything. Distribute the complete file as it exists in the central proposal.

### Smart merge for existing files

If the target file already exists:
1. **Do NOT overwrite the existing file**
2. **Compare existing content with the new content**
3. If the new file has tasks/stories not in the target, add them at the end
4. Always keep the original content intact

### Traceability header

Add at the BEGINNING of each distributed file (before the original content):
```markdown
> 📎 This file is a distribution from Sprint {{SPRINT_ID}} of the centralized proposal [`{{PROPOSAL_SLUG}}`](.quinoto-spec/proposals/{{PROPOSAL_SLUG}}/proposal.md).
> Modifications should be made in the central proposal and redistributed with `/quinotospec.distribute`.
> 
---
```

**Note**: The header is added WITHOUT modifying the original file content.

---

## Step 4 — Distribution report

Upon completion, generate a summary:

| Component | Proposal | Files distributed | Target path |
| --- | --- | --- | --- |
| auth-service | ✅ | 5 | `./auth-service/.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/proposals/{{PROPOSAL_SLUG}}/` |
| user-service | ✅ | 5 | `./user-service/.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/proposals/{{PROPOSAL_SLUG}}/` |

---

## Step 5 — Update Changelog

Once distribution is complete, you MUST run the `quinotospec-update-changelog` skill.

- **Action Title**: Proposal Distributed to Sprint {{SPRINT_ID}}: {{PROPOSAL_SLUG}}
- **Summary**: Distributed artifacts from '{{PROPOSAL_SLUG}}' for Sprint {{SPRINT_ID}} to [N] services: [list of services].
