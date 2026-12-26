---
name: quinotospec-norns
description: The Norns — atomic versioning and semver changelog without drift. Synchronizes version across all docs, generates v2 entry, and validates without leaving gaps.
---

# Skill: Quinotospec Norns — The Norns

> The 3 Norns weave fate under Yggdrasil. This skill weaves the version into every thread of the project without leaving one frayed.

## When to use

- Before any `release`, `bump`, or tag
- When `manifest.json` vs `.version` vs `install.sh` vs `README` vs `ARCHITECTURE.md` vs `CHANGELOG.md` drift
- As a pre-`quinotospec.release` gate

## Invocation

```bash
/quinotospec-norns --to 3.2.0
/quinotospec-norns --to 3.2.0 --dry-run
/quinotospec-norns --check   # only reports drift without touching
```

## Behavior

### 1. Check (drift detection)

Reads and compares:

| Source | Field | Expected |
|--------|-------|----------|
| `.version` | content | `X.Y.Z` |
| `manifest.json` | `version`, `workflows`, `skills`, `rules` | Real FS (`find ... \| wc -l`) |
| `install.sh` | `INSTALLER_VERSION=` | Equal to `.version` |
| `README.md` / `README_EN.md` | badges `version-`, `workflows-`, `skills-`, `rules-` | Equal to manifest |
| `docs/ARCHITECTURE.md` | diagram `workflows/skills/rules` + headings `Workflows (N)` | Equal to FS |
| `CHANGELOG.md` | `## [X.Y.Z]` exists for current version | — |
| `V3_ROADMAP.md` | `Current version:` | Equal to `.version` |
| `scripts/validate-all.sh` | `EXPECTED_COUNTS` (derived from `manifest.json`) | Equal to FS |
| `agent-dist/templates/schema-template.yaml` | `template:` refs exist | — |

If there is a mismatch → report `OK/DRIFT` table and exit with code 1 in `--check`.

### 2. Atomic bump (`--to X.Y.Z`)

1. Validate semver `X.Y.Z` and that `X.Y.Z > current` (semver compare)
2. Determine edition:
   - `3.x` → `Warband: Hird`
   - `2.7+` → `Yggdrasil — Tiwaz Rune`
   - `2.1-2.6` → `Berserker`
   - `2.0` → `Possessed`
3. Run `scripts/update-version.sh X.Y.Z` (portable `sed -i.bak`)
4. Extra post-sync (what `update-version.sh` did not do before):
   - `README.md` / `README_EN.md` badges `version-`, `skills-`, `rules-`, `workflows-` + baseline rule counts
   - `docs/ARCHITECTURE.md` diagram + headings
   - `V3_ROADMAP.md` `Current version:`
   - `scripts/validate-all.sh` `EXPECTED_COUNTS`
   - Verify `schema-template.yaml` templates exist (no dangling refs)
5. Generate v2 changelog entry if the project uses `changelog/`:
   - `changelog/YYYY-MM-DD-NORN-bump-X.Y.Z.md` from `changelog-entry-template.md`
   - Includes `git diff --stat specs/..` if there are specs
6. Validate: `bash tests/run-all-tests.sh && bash scripts/validate-all.sh --strict` (or `--internal-only` if no network)
7. Report `git status --short` and suggest `git add -A && git commit -m "chore: bump version to X.Y.Z (Norns)"`

### 3. Dry-run

With `--dry-run` does not write, only prints proposed diff (uses `diff -u` per file).

## Rules

- Never edit `CHANGELOG.md` manually → Norns does it atomically
- Never leave drift: if `--check` fails, blocks `release` (BLOCKING)
- Portable: `sed -i.bak` + `rm *.bak`, `grep -oE` not `-P`, `shopt -s globstar` safe

## Integration

- `quinotospec.release` must invoke `quinotospec-norns --to X` before tagging
- `validate-all.sh` already delegates counting to Norns as source of truth
