---
name: quinotospec-health
description: Detect orphaned files, inconsistencies between _archived/ and active proposals, and integrity issues in the .quinoto-spec/ structure. For the executive dashboard, see @quinotospec.status.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.health` command delegates here by file.

Objective: run a complete technical integrity check of the QuinotoSpec system. This workflow focuses on **structural integrity** (files, references, orphans). For progress and velocity metrics, use `@quinotospec.status`.

## Prerequisites

- `.quinoto-spec/` must exist.
- Git must be available for branch checking.

---

### Step 1 — Check discovery integrity

1. Verify that `.quinoto-spec/discovery/` exists.
2. List the expected files and verify their presence:

| File | Expected | Additional check |
|------|----------|------------------|
| `01-stack-profile.md` | Yes | Extract `**Discovery Date:**`, verify < 30 days |
| `02-overview.md` | Yes | |
| `03-architecture.md` | Yes | |
| `04-endpoints-and-openapi.md` | Yes | |
| `05-data-and-services.md` | Yes | |
| `06-devops-ci-security.md` | Yes | |
| `07-findings-and-recommendations.md` | Yes | |
| `08-product-and-agreements.md` | Yes | Verify it is not empty (only placeholders) |

3. Report: *"Discovery: {{N}}/8 files present. {{M}} with issues."*

### Step 2 — Check proposal consistency

1. List folders in `.quinoto-spec/proposals/` (excluding `_archived/`).
2. For each active proposal:
   - Verify that `proposal.md` exists
   - Verify that the prefix in `proposal.md` is registered in `prefix-registry.md`
   - Verify that `*_tasks.md` files reference stories that exist in `user-stories.md`
3. List entries in `prefix-registry.md` and verify that each prefix has a corresponding proposal folder.
4. Detect:
   - Registered prefixes without a proposal → orphaned
   - Proposals without a registered prefix → no traceability
   - `*_tasks.md` without `user-stories.md` → inconsistent

### Step 3 — Check _archived/

1. List folders in `.quinoto-spec/proposals/_archived/`.
2. For each archived proposal:
   - Verify that `proposal.md` has `**Status:**` set to `✅ Completed` or `🔴 Archived` (Spanish artifacts: `**Estado:**` with `✅ Completada` or `🔴 Archivada`)
   - Verify that the prefix is moved to the `## Archived` section (or `## Archivados`) in `prefix-registry.md`
3. Detect:
   - Proposals in `_archived/` with incorrect status
   - Prefixes not moved to the Archived section

### Step 4 — Check orphaned files

1. Search for files in `.quinoto-spec/` that do not belong to the expected structure:

| Directory | Expected files |
|-----------|---------------|
| `discovery/` | 8 files `0X-*.md` (01-08) |
| `proposals/` | `proposal.md`, `user-stories.md`, `*_tasks.md` |
| `scripts/` | `temp_*.py`, `temp_*.sh`, `temp_*.js` |
| `sprints/` | `base-config.yml`, `sprint-*/` |
| `rfc/` | `RFC-*.md` |
| `.quinoto-spec/` root | `prefix-registry.md`, `schema.yaml`, `changelog/` or `quinoto-spec-changelog.md` |

2. Report any unexpected files.

### Step 5 — Check freshness

1. Read `**Discovery Date:**` from `01-stack-profile.md`.
2. If > 30 days: *"⏰ Discovery outdated ({{N}} days). Run @quinotospec.refresh-discovery."*
3. Run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict`.
4. Query `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json` for the latest v1/v2 entry.
5. If > 14 days without entries: *"⚠️ No changelog activity for {{N}} days."*

### Step 5b — Docs↔code drift (Elephant-Goldfish)

1. Compare paths, symbols, and commands cited in `specs/`, `discovery/`, `README*.md`, and `docs/` against the actual code.
2. Classify findings: `INFO` (minor reference), `WARN` (outdated path or command), `BLOCKING` (approved spec contradicts the code).
3. Write `.quinoto-spec/reviews/drift-report.md` and, if `--json`, `.quinoto-spec/reviews/drift-report.json`.
4. Do not auto-correct: report and suggest `@quinotospec.refresh-discovery` or updating the doc.

### Step 6 — Check branches (requires git)

1. Run `git branch --merged` and detect merged branches that are not `main`/`master`/`develop`.
2. List stale branches (merged but not deleted).
3. Do NOT delete — only list.

### Step 7 — Generate health report

Create `.quinoto-spec/HEALTH_REPORT.md` with:

```markdown
# Health Report — {{YYYY-MM-DD}}

## Overall Score: {{SCORE}}/100

| Category | Score | Status |
|----------|-------|--------|
| Discovery | {{N}}/8 | ✅/⚠️/❌ |
| Proposals | {{N}}/{{M}} | ✅/⚠️/❌ |
| _archived/ | {{N}}/{{M}} | ✅/⚠️/❌ |
| Orphans | {{N}} | ✅/⚠️/❌ |
| Freshness | — | ✅/⚠️/❌ |
| Branches | {{N}} stale | ✅/⚠️/❌ |

## Issues Found

| Category | Issue | Recommendation |
|----------|-------|----------------|
| | | |

## Stale Branches

{{LIST}}
```

### Step 8 — Changelog (MANDATORY)

Run the `quinotospec-update-changelog` skill.
- **Action Title**: Health Check: {{SCORE}}/100
- **Summary**: Health check executed. {{N}} issues found. Score: {{SCORE}}/100.

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--quick` | Score only, no detailed report |
| `--skip-branches` | Do not check git branches |
| `--json` | JSON format output |

## Examples

```
@quinotospec.health
@quinotospec.health --quick
@quinotospec.health --skip-branches
```
