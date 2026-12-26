---
name: quinotospec-export
description: Export proposals, tasks and user stories to external formats (JSON, CSV, consolidated Markdown)
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.export` command delegates here by file.

# Skill: Export

Exports data from `.quinoto-spec/` to external formats for integration with project management tools (Jira, GitHub Projects) or for reporting.

## Prerequisites

- The project has `.quinoto-spec/` with at least one proposal
- Write permissions are available in the output directory

## Instructions

### Step 1 - Determine Export Scope
Receives parameters:
- `--proposal`: Slug of a specific proposal (default: all)
- `--format`: Output format (`json`, `csv`, `markdown`, `jira-csv`) (default: `json`)
- `--output`: Output directory or file (default: `.quinoto-spec/exports/`)
- `--include`: What to export (`all`, `proposals`, `tasks`, `stories`) (default: `all`)

### Step 2 - Gather Data

Run `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json` and use the normalized snapshot. Exclude `all_tasks.md` from primary sources.

Depending on the scope:

**Proposals:**
- Read each `proposal.md` in `.quinoto-spec/proposals/*/`
- Extract: slug, title, status, creation date, prefix, description, affected files

**User Stories:**
- Read each `user-stories.md`
- Extract: US_ID, title, description, acceptance criteria, status

**Tasks:**
- Read each `*_tasks.md`
- Extract: TASK_ID, title, description, status, dependencies, criteria

### Step 3 - Transform According to Format

**JSON:**
```json
{
  "export_date": "2026-04-15T10:30:00Z",
  "quinotospec_version": "2.0.0",
  "proposals": [
    {
      "slug": "auth-jwt",
      "title": "Implement JWT Auth",
      "status": "In Progress",
      "prefix": "AUTH-a1b2",
      "created": "2026-04-01",
      "user_stories": [...],
      "tasks": [...]
    }
  ]
}
```

**CSV:**
```csv
type,id,title,status,proposal,description
proposal,auth-jwt,Implement JWT Auth,in_progress,AUTH-a1b2,...
story,US-AUTH-a1b2-001,Login endpoint,in_progress,auth-jwt,...
task,TSK-AUTH-a1b2-001,Create endpoint POST /login,completed,auth-jwt,...
```

Escape cells starting with `=`, `+`, `-` or `@` to prevent executable formulas when opening the CSV.

**Jira CSV (for import into Jira):**
```csv
Summary,Issue Type,Description,Priority,Status,Labels
"Implement JWT Auth","Epic","...","High","In Progress","quinotospec,auth"
"Login endpoint","Story","...","High","In Progress","quinotospec,auth"
"Create endpoint POST /login","Task","...","Medium","Done","quinotospec,auth"
```

**Consolidated Markdown:**
Generate a single Markdown file with all information formatted for human readability.

### Step 4 - Write Output File
1. Create `.quinoto-spec/exports/` if it does not exist
2. Write file with name: `export-{proposal|all}-{YYYYMMDD}.{ext}`
3. Report path and size of the generated file

### Step 5 - Export Summary
```
Export completed:
  Format: JSON
  Files: 1 proposal, 4 stories, 12 tasks
  Output: .quinoto-spec/exports/export-all-20260415.json
  Size: 15KB
```

## Expected Output

- Export file in `.quinoto-spec/exports/`
- Summary with count of exported items
- Changelog entry

## Parameters

| Parameter | Description | Required | Default |
|-----------|-------------|----------|---------|
| `--proposal` | Slug of a specific proposal | No | all |
| `--format` | Format (json, csv, markdown, jira-csv) | No | json |
| `--output` | Output path | No | .quinoto-spec/exports/ |
| `--include` | What to export (all, proposals, tasks, stories) | No | all |
| `--compress` | Compress output with gzip | No | false |

## Examples

### Export Everything to JSON
```
@quinotospec.export
```

### Export a Proposal to CSV
```
@quinotospec.export --proposal auth-jwt --format csv
```

### Export for Jira Import
```
@quinotospec.export --format jira-csv --output ./jira-import.csv
```

### Export Only Tasks
```
@quinotospec.export --include tasks --format csv
```

### Export as Readable Markdown
```
@quinotospec.export --format markdown --proposal auth-jwt
```

## Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| No proposals | .quinoto-spec/proposals/ is empty | Create proposals first with @quinotospec.create-proposal |
| Permission denied | No write permissions | Check output directory permissions |
| Unsupported format | Typo in --format | Use: json, csv, markdown, jira-csv |

**MANDATORY Final Instruction (Changelog):**
Once the export is completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Export: {format} ({count} items)
- **Summary**: Exported {N} items to {format} format. File: {path}.
