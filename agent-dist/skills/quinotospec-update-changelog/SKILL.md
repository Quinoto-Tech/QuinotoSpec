---
name: quinotospec-update-changelog
description: Automates updating the changelog — v1 (single-file) or v2 (file-per-entry in changelog/). Auto-detects format.
---

# Skill: quinotospec-update-changelog

This skill standardizes the project changelog. The canonical format is v2; v1 is only kept as a read/write adapter for legacy projects:

- **v2 (canonical)**: individual files in `.quinoto-spec/changelog/YYYY-MM-DD-PREFIX-SLUG.md`.
- **v1 (legacy)**: single file `.quinoto-spec/quinoto-spec-changelog.md`.

The skill detects the active format, but a new entry in a v2 project is always written as a v2 file. Existing entries are never deleted. Use `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json` to read and deduplicate.

## Output language

All changelog entries (titles, summaries, details) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

---

## Format Auto-Detection

```text
IF .quinoto-spec/changelog/ EXISTS → use v2
ELSE IF .quinoto-spec/quinoto-spec-changelog.md EXISTS → use v1 legacy and warn
ELSE → use v2 by default
```

---

## A. v1 Mode — Single File (Legacy)

This mode is only used when the project does not yet have a `changelog/` directory. New installations should migrate to v2.

### Basic Usage

When you need to update the changelog in v1 format, follow these instructions:

1. **Identify File**: The target file is `.quinoto-spec/quinoto-spec-changelog.md`.
2. **Read Content**: Read the current file to identify the insertion position (right below the main title `# QuinotoSpec Changelog`).
3. **Entry Format**:
    
    ```markdown
    ## [Date: YYYY-MM-DD] - [Action Title]
    ### Summary
    - [Detail 1]
    - [Detail 2]
    **Time Saved**: ~{Human Time} (AI: {AI Time} vs Human: {Human Time})
    ```

4. **Metrics Calculation**:
    - **AI Time**: Actual execution time.
    - **Human Time**: Estimate of manual time (10x-50x AI Time).
    - Add the `**Time Saved**: ...` line.

5. **Insertion**:
    - Insert the new entry at the BEGINNING of the file, but ALWAYS below the h1 title `# QuinotoSpec Changelog` and any introductory description.

### Maintenance and Ordering (v1)

- If the file does not have the title `# QuinotoSpec Changelog`, create it at the top.
- Make sure to leave a blank line between entries.

### Example of Correct Ordering

```markdown
# QuinotoSpec Changelog

## [Date: 2026-01-30] - Recent Action (New)
...

## [Date: 2026-01-29] - Previous Action
...
```

---

## B. v2 Mode — Individual Files (Append-Only)

The v2 format is append-only. A revert is recorded as a new entry with `type: revert`; an existing entry is never deleted or edited.

### B.1 — Create New Entry

When the project uses v2 format, each entry is a separate file in `.quinoto-spec/changelog/`:

1. **Verify directory**: Ensure `.quinoto-spec/changelog/` exists. If not, create it (and add `.gitignore` with `INDEX.md` content inside).

2. **Generate filename**:
   ```
   changelog/YYYY-MM-DD-PREFIX-SLUG.md
   ```
   Where:
   - `YYYY-MM-DD` = today's date
   - `PREFIX` = proposal prefix (from prefix-registry.md), or `ZZZZ` if there is no associated proposal
   - `SLUG` = short kebab-case version of the title (max 40 chars)

   Example: `changelog/2026-06-12-AUTH-a1b2-login-endpoint.md`

3. **Use template**: Copy `agent-dist/templates/changelog-entry-template.md` as a base and replace placeholders:
   - `{{DATE}}` → current date
   - `{{TITLE}}` → action title
   - `{{SUMMARY}}` → bullet points of the summary (each line with `- `)
   - `{{HUMAN_TIME}}` → human time estimate
   - `{{AI_TIME}}` → actual execution time

4. **Write file**: Create the file in `.quinoto-spec/changelog/`.

5. **Regenerate INDEX.md** (if it exists or if `--v2` is used):
   - List all `*.md` files in `changelog/` except `INDEX.md`.
   - Sort by date descending (from the filename).
   - Generate `changelog/INDEX.md` with a table of contents:
     ```markdown
     # Changelog INDEX — Auto-Generated
     
     **DO NOT EDIT MANUALLY** — Regenerated when adding entries.
     
     | Date | Title | Prefix | File |
     |------|-------|--------|------|
     | 2026-06-12 | Login Endpoint | AUTH-a1b2 | `2026-06-12-AUTH-a1b2-login-endpoint.md` |
     ```
   - **Important**: INDEX.md is in `.gitignore` and is never committed.

### B.2 — Flags for v2 Mode

| Flag | Description |
|------|-------------|
| `--v2` | Force v2 mode (even if changelog/ does not exist) |
| `--no-index` | Do not regenerate INDEX.md |
| `--prefix PREFIX` | Prefix for the filename (overrides auto-detection) |
| `--slug SLUG` | Slug for the filename (overrides auto-generation) |

### B.3 — v2 Examples

```text
@quinotospec-update-changelog --title "Task: TSK-AUTH-a1b2-001 Login" --summary "Implemented login endpoint\nAdded unit tests"
# → changelog/2026-06-12-AUTH-a1b2-login.md

@quinotospec-update-changelog --v2 --title "Hotfix: CORS" --summary "Fixed CORS in production"
# → changelog/2026-06-12-ZZZZ-hotfix-cors.md

@quinotospec-update-changelog --title "Refactor DB" --summary "Extracted data layer" --no-index
# → Does not regenerate INDEX.md
```

---

## C. Shared Flags (v1 + v2)

### --dry-run
Simulates the insertion without modifying files:
```
/quinotospec-update-changelog --dry-run --title "My Action" --summary "Detail 1\nDetail 2"
```
Shows how the entry would look without writing it. In v2, it also shows the proposed filename.

### --validate-only
Only validates the format of the existing changelog without adding anything:
```
/quinotospec-update-changelog --validate-only
```
Reports: "X valid entries, Y entries with incorrect format"
In v2, validates all files in `changelog/`.

### --title and --summary
Allows passing title and summary as parameters instead of interactive mode:
```
/quinotospec-update-changelog --title "Task: TSK-AUTH-a1b2-001" --summary "Implemented login endpoint\nAdded unit tests"
```

---

## D. Format Validation

### v1
1. **Verify structure**: Each entry must have:
   - H2 heading with format `## [Date: YYYY-MM-DD] - Title`
   - `### Summary` section with at least one bullet point
   - Metrics line `**Time Saved**:` (optional but recommended)

2. **If malformed entries are detected**:
   - Report to the user: "Found X entries with incorrect format in the changelog"
   - List the problematic entries with their line number
   - Ask if the user wants to fix them before inserting the new entry
   - If the user confirms, fix the malformed entries first

3. **Date validation**:
   - The new entry's date must not be earlier than the last entry
   - If it is, warn: "Warning: Today's date is earlier than the last changelog entry"

### v2
1. **Verify structure**: Each file must have:
   - H2 heading with format `## [Date: YYYY-MM-DD] - Title`
   - `### Summary` section with at least one bullet point
   - Metrics line `**Time Saved**:` (optional but recommended)

2. **Filename validation**:
   - Must match pattern `YYYY-MM-DD-PREFIX-SLUG.md`
   - The date in the filename must match the date in the heading

3. **Orphan files**: Detect files in `changelog/` that are not `*.md` or are empty.

---

## E. Error Handling

- If the directory/file does not exist → create it with the title `# QuinotoSpec Changelog`.
- If you lack write permissions → report the error and suggest checking permissions.
- If an entry's format is ambiguous → ask the user before modifying.
- If v2 and the filename already exists → add a numeric suffix (`-2`, `-3`).
- If the `changelog-entry-template.md` template is not found → use a hardcoded plain format.
