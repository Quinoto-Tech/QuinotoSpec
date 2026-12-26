---
name: quinotospec-sprint-create
description: Creates the structure of a new sprint with empty configuration
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.sprint-create` command delegates here by file.

This workflow creates a new sprint with its initial configuration.

**Required Parameters:**
- `SPRINT_ID`: Sprint identifier (e.g. `1`)
- `SPRINT_NAME`: Sprint name (e.g. `Rapiboy Integration`)

---

## Step 1 — Create folder structure

1. Check if `.quinoto-spec/sprints/` exists. If not, run `@quinotospec.sprints.init` first.
2. Create the folder `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/`.
3. Create the subfolder `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/proposals/`.

---

## Step 2 — Create sprint configuration

Check if `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/sprint-config.yml` exists:

### A. If the file does NOT exist:
- Create it with the reference schema.

```yaml
# Specific Sprint Details
sprint_id: {{SPRINT_ID}}
sprint_name: "{{SPRINT_NAME}}"
duration_weeks: 2
start_date: YYYY-MM-DD

# Proposal priority (slugs in order of importance)
proposal_priority:
  - ""
```

- Notify the user: "Sprint {{SPRINT_ID}} structure has been created: '{{SPRINT_NAME}}'. Configuration file: `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/sprint-config.yml`. Please complete the date information and proposal priority."
- **MANDATORY Final Instruction (Changelog):** You MUST execute the `quinotospec-update-changelog` skill.
  - **Action Title**: Sprint Created: Sprint {{SPRINT_ID}} — {{SPRINT_NAME}}
  - **Summary**: Created Sprint {{SPRINT_ID}} structure ('{{SPRINT_NAME}}') in `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/`.

### B. If the file already exists:
- Notify the user: "Sprint {{SPRINT_ID}} already exists. File: `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/sprint-config.yml`"
- No state changes — skip changelog entry.

---

**Next step:** Use `@quinotospec.sprint.plan` to plan the sprint tasks.
