---
name: quinotospec-diff
description: Compares versions of proposals, user stories and tasks showing changes between dates or between states.
---

# Skill: quinotospec-diff

Compares different versions of QuinotoSpec files to visualize changes over time. Useful for understanding the evolution of a proposal, detecting unauthorized modifications or creating audit trails.

## Execution Instructions

### Step 1 - Identify Comparison Target
Receives the following parameters:
- `--file`: File to compare (relative path within `.quinoto-spec/`)
- `--proposal`: Proposal slug (compares all proposal files)
- `--from`: Source version (date `YYYY-MM-DD` or tag `v1`, `v2`, etc.)
- `--to`: Target version (date or `current`) (default: `current`)
- `--type`: Diff type (`content`, `status`, `structure`) (default: `content`)

### Step 2 - Obtain Versions
1. For date comparison:
   - Consult `backup.py list` and `backup.py verify` to locate a verified backup from that date
   - If no verified backup, use git history: `git show HEAD@{YYYY-MM-DD}:path/to/file`
   - If the file was not versioned, report error
2. For tag comparison:
   - Search tags in git: `git show v1:path/to/file`
3. For `current`:
   - Read the current file from the filesystem

### Step 3 - Generate Diff
Based on `--type`:
- **content**: Line-by-line diff (unified diff format)
- **status**: Status changes only (checkboxes, completion markers)
- **structure**: Structure changes (added/removed headings, moved sections)

### Step 4 - Format Output
Show the diff with:
- Added lines in green (`+`)
- Removed lines in red (`-`)
- Context lines in gray
- Summary at the end: X added, Y removed, Z modified

## Examples

### Proposal Diff
```
/quinotospec-diff --proposal auth-jwt --from 2026-01-15
```

### User Stories Diff
```
/quinotospec-diff --file proposals/auth-jwt/user-stories.md --from 2026-01-15 --to current
```

### Status Diff (Completion Changes Only)
```
/quinotospec-diff --proposal auth-jwt --type status --from 2026-01-01
```

### Diff Between Two Branches
```
/quinotospec-diff --file proposals/auth-jwt/proposal.md --from git:main --to git:feature/auth
```

## Parameters

| Parameter | Description | Required | Default |
|-----------|-------------|----------|---------|
| `--file` | Specific file to compare | No* | N/A |
| `--proposal` | Proposal slug (compares all) | No* | N/A |
| `--from` | Source version (date, tag, or git:branch) | Yes | N/A |
| `--to` | Target version (date, tag, git:branch, current) | No | current |
| `--type` | Diff type (content, status, structure) | No | content |
| `--output` | Format (text, json) | No | text |

*Requires `--file` or `--proposal` (mutually exclusive)

## Important Notes

- Requires the project to have git initialized for historical comparisons
- Verified backups from the external store take priority over git history
- If a version cannot be obtained, clearly report what is missing
- The `status` diff is especially useful for viewing task progress without content change noise
- Run `quinotospec-update-changelog` if the diff generates a saved report
