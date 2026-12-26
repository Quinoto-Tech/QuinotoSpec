---
name: quinotospec-release
description: Automates the release process: version bump, changelog consolidation, tagging, and publishing
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.release` command delegates here by file.

# Skill: Release

Objective: automate the release process for QuinotoSpec or any project using the methodology. Follows the process documented in `CONTRIBUTING.md`.

## Preconditions

- Changelog must exist (v1 in `.quinoto-spec/quinoto-spec-changelog.md` or v2 in `.quinoto-spec/changelog/`) with entries since the last release.
- `.version` must exist with the current version.
- `CHANGELOG.md` (QuinotoSpec package root) must exist with entries since the last release.
- Git must be available and the working tree clean.

---

### Step 1 — Analyze changes since last release

1. Find the latest git tag: `git describe --tags --abbrev=0`
2. Read `CHANGELOG.md` (root) and `.version` from the QuinotoSpec package.
3. Extract all entries after the latest tag date.
4. If there are no previous tags, consider all changelog entries.
4. Classify the found changes:

| Type | Keywords in entries | Bump |
|------|---------------------|------|
| BREAKING | "breaking", "incompatible", "removes", "migration" | Major |
| Feature | "new skill", "new workflow", "new feature", "adds" | Minor |
| Fix / Docs | "fixes", "fix", "documentation", "improvement" | Patch |

### Step 2 — Determine and confirm version bump

1. Based on Step 1 classification, determine the suggested bump:
   - If there's at least 1 BREAKING → Major
   - If there's at least 1 Feature and 0 BREAKING → Minor
   - If only Fix/Docs → Patch
2. Run `quinotospec-norns --check` to read the current version (canonical source `.version`) and detect pre-existing drift between `.version`, `manifest.json`, `install.sh`, `README.md`/`README_EN.md`, `docs/ARCHITECTURE.md`, `CHANGELOG.md`, `V3_ROADMAP.md`, and `scripts/validate-all.sh`. If it reports `DRIFT`, show it to the user — Step 4 corrects it, but the user must be aware before confirming.
3. Calculate the new version by applying the suggested bump (semver) to the current version.
4. Show the user:
   ```
   Release Plan ──────────────────────────────
   Current version:  {{CURRENT}}
   New version:      {{NEW}} ({{BUMP_TYPE}})
   Changes:          {{N}} changelog entries
   ─────────────────────────────────────────────
   Confirm release? (yes/no)
   ```
5. If the user responds "no", ask which bump to force: `--bump major|minor|patch`.

### Step 3 — Consolidate changelog

1. Add a release header at the start of the changelog (below the title):
   ```markdown
   ## [{{NEW}}] - {{YYYY-MM-DD}}
   ```
2. Group entries under the header.
3. Don't modify individual entries — only add the grouping header.

### Step 4 — Update version in files (delegated to Norns)

1. Run `quinotospec-norns --to {{NEW}}` (or with `--dry-run` if the release was run with `--dry-run`). This replaces manual file updates: Norns atomically synchronizes `.version`, `version-`/`skills-`/`rules-`/`workflows-` badges in `README.md`/`README_EN.md`, the diagram and headings in `docs/ARCHITECTURE.md`, `V3_ROADMAP.md` (`Current version:`) and `scripts/validate-all.sh` (`EXPECTED_COUNTS`), and validates no dangling references remain in `schema-template.yaml`.
2. If Norns reports an error or unresolvable drift, **STOP** the release and show the report to the user — don't continue to Step 5 on an inconsistent base.
3. Norns already runs `bash tests/run-all-tests.sh && bash scripts/validate-all.sh --strict` as part of its own bump flow — no need to repeat it in this step.

### Step 5 — Create tag and show instructions

1. Create git tag:
   ```bash
   git tag -a {{NEW}} -m "Release {{NEW}}: {{FIRST_ENTRY_SUMMARY}}"
   ```
2. Show the user the suggested commands to complete:
   ```
   Release {{NEW}} created locally. To publish:
     git push origin main
     git push origin {{NEW}}
   ```
3. If the project has a detected GitHub remote, suggest:
```
    To create the release on GitHub:
      gh release create {{NEW}} --title "{{NEW}}" --notes-file CHANGELOG.md
```

### Step 6 — Changelog (MANDATORY)

Run the `quinotospec-update-changelog` skill.
- **Action Title**: Release {{NEW}}
- **Summary**: Release {{NEW}} generated. Type: {{BUMP_TYPE}}. {{N}} changes included.

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--dry-run` | Analyze and suggest bump without making changes |
| `--bump major` | Force major bump |
| `--bump minor` | Force minor bump |
| `--bump patch` | Force patch bump |
| `--skip-tag` | Don't create git tag |

## Examples

```
@quinotospec.release
@quinotospec.release --dry-run
@quinotospec.release --bump patch
```
