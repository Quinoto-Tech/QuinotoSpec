---
name: quinotospec-refresh-discovery
description: Refreshes only the discovery files affected by recent project changes, without regenerating all 8 complete files
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.refresh-discovery` command delegates here by file.

# Skill: Refresh Discovery

This workflow detects what has changed in the project since the last discovery and updates only the affected files in `.quinoto-spec/discovery/`.

**Optional Parameter:**
- `SERVICE_PATH`: Relative path to the sub-project to refresh (e.g., `./services/auth-service`). If not specified, operates on the project root directory. This parameter is used by `quinotospec.stack-discovery` when it detects outdated discoveries in individual services.

**Precondition**: The full discovery (`quinotospec.discovery`) must have been run at least once in the target directory. If `{{SERVICE_PATH}}/.quinoto-spec/discovery/` (or `.quinoto-spec/discovery/` at the root) doesn't exist, redirect the user to run `quinotospec.discovery` first.

---

## Step 1 — Verify last discovery date

1. Read `.quinoto-spec/discovery/01-stack-profile.md` and extract the `**Discovery Date:**` field.
2. Calculate how many days have passed since that date.
3. Report: *"Last discovery: [date] ([N] days ago)"*.

---

## Step 2 — Detect files modified since last discovery

Search for files modified since the extracted `**Discovery Date:**`:

```bash
git diff --name-only HEAD@{<discovery-date>} HEAD
```

If git isn't available, list files with modification date after the discovery date.

Classify changes by impact area:

| Modified file | Affected discovery |
| --- | --- |
| `package.json`, `requirements.txt`, `go.mod`, etc. | `01-stack-profile.md` |
| Route/controller/view files | `04-endpoints-and-openapi.md` |
| Model/migration/schema files | `05-data-and-services.md` |
| `.github/workflows/`, `Dockerfile`, `.env.example` | `06-devops-ci-security.md` |
| Any file with significant bugs/refactors | `07-findings-and-recommendations.md` |

---

## Step 3 — Regenerate only affected files

For each discovery file identified as impacted:
1. Read the current discovery file.
2. Analyze the related changes in the source code.
3. Update **only the affected sections** of the discovery file, keeping the rest intact.
4. Update the `**Discovery Date:**` field to today in `01-stack-profile.md`.

If there are no relevant changes → report: *"No changes detected that require updating the discovery."*

---

## Step 4 — Refresh report

When finished, generate a summary of:
- Updated discovery files: [list]
- Unchanged files: [list]
- Attention areas detected during the refresh (if applicable)

**MANDATORY Final Instruction (Changelog):**
Once completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Discovery Refreshed
- **Summary**: Updated [N] discovery files: [list]. Previous last discovery: [previous date].
