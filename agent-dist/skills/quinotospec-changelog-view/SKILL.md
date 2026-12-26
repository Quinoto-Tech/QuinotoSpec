---
name: quinotospec-changelog-view
description: Displays the consolidated project changelog, combining entries from v2 format (changelog/) and v1 (quinoto-spec-changelog.md). Offers filters by date, prefix and type.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.changelog-view` command delegates here by file.

# Skill: Changelog View

Workflow to visualize the project's change history in a consolidated manner. Automatically detects whether the project uses v1 format (single file), v2 (`changelog/` directory), or both.

The read source of truth is `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json`. Do not manually interpret files before consulting the parser.

## Preconditions

- The working directory must be the project root.
- If neither `.quinoto-spec/changelog/` nor `.quinoto-spec/quinoto-spec-changelog.md` exists, show message: "No changelog available. Run an action that generates changes first."

---

### Step 1 — Detect active format(s)

1. Check existence of `.quinoto-spec/changelog/`.
2. Check existence of `.quinoto-spec/quinoto-spec-changelog.md`.
3. Determine mode:
   - If `changelog/` exists → **v2 active**
   - If `quinoto-spec-changelog.md` exists and NOT `changelog/` → **v1 active**
   - If both exist → **hybrid mode** (show both, detect duplicates)

---

### Step 2 — Collect entries

Run:
```bash
python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json
```

Use the output to sort by date descending, filter and deduplicate. Accepts headings with and without `Date:`, `Summary`/`Resumen` and `Time Saved`/`Tiempo Ahorrado`.

---

### Step 3 — Detect duplicates (hybrid mode only)

1. Compare v1 and v2 entries by date + title.
2. If an entry appears in both formats, show only the v2 one (more recent).
3. Report: "X duplicate entries found (showing v2 version)."

---

### Step 4 — Display consolidated view

Show in descending date order:

```markdown
# 📋 Consolidated Changelog — {{PROJECT_NAME}}

Format: v2 (changelog/) | v1 (quinoto-spec-changelog.md)  ← active
{{TOTAL_ENTRIES}} total entries
╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌

{{ENTRY_1}}
╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌

{{ENTRY_2}}
...
```

Each entry is displayed with:

```
## [Date: YYYY-MM-DD] - Title
- File: changelog/YYYY-MM-DD-PREFIX-slug.md (v2)
- Prefix: PREFIX (if applicable)

### Summary
- detail 1
- detail 2

**Time Saved**: ~Xh (AI: Ym vs Human: Zm)
```

---

### Step 5 — Filter (optional)

Support filter flags:

| Flag | Description |
|------|-------------|
| `--days N` | Show only entries from the last N days |
| `--prefix PREFIX` | Filter by proposal prefix |
| `--search TEXT` | Search in summaries and titles |
| `--since YYYY-MM-DD` | Show from specific date |
| `--until YYYY-MM-DD` | Show until specific date |
| `--limit N` | Show only the N most recent entries |
| `--json` | JSON output for processing |

Examples:
```
@quinotospec.changelog-view
@quinotospec.changelog-view --days 7
@quinotospec.changelog-view --prefix AUTH
@quinotospec.changelog-view --search "delta-spec" --limit 5
@quinotospec.changelog-view --days 30 --json
```

---

### Step 6 — JSON output (if --json)

```json
{
  "project": "{{PROJECT_NAME}}",
  "total": 42,
  "formats": ["v2", "v1"],
  "entries": [
    {
      "date": "2026-06-12",
      "title": "Recent Action",
      "prefix": "AUTH",
      "file": "changelog/2026-06-12-AUTH-a1b2-login.md",
      "format": "v2",
      "summary": ["detail 1", "detail 2"],
      "time_saved": "~2h (AI: 5m vs Human: 2h)"
    }
  ]
}
```

---

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--days N` | Last N days |
| `--prefix PREFIX` | Filter by prefix |
| `--search TEXT` | Search text |
| `--since YYYY-MM-DD` | From date |
| `--until YYYY-MM-DD` | Until date |
| `--limit N` | Maximum N entries |
| `--json` | JSON output |
| `--v1-only` | Force v1 format only |
| `--v2-only` | Force v2 format only |

---

## Error Handling

- If no changelog exists: show message and suggest running an action that generates changes.
- If `changelog/` has corrupted entries (missing frontmatter or invalid heading): list them as "malformed" and continue.
- If both v1 and v2 are empty: show "Empty changelog."
