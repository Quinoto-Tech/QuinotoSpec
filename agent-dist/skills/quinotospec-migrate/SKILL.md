---
name: quinotospec-migrate
description: Migrate between QuinotoSpec versions with breaking change detection and automatic backup
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.migrate` command delegates here by file.

# Skill: Migrate

Migrates the `.quinoto-spec/` structure from one QuinotoSpec version to another. Detects breaking changes, generates automatic backup, and validates post-migration.

## Prerequisites

- The project has `.quinoto-spec/` initialized
- The current version and target version are known
- The new version installer is available

## Instructions

### Step 1 - Detect Current Version
1. Look for `.quinoto-spec/.version` or `.quinoto-spec/manifest.json` to determine the current version
2. If no version file exists, try to detect by structure:
   - If it has `agents/` -> v2.0+
   - If it has 12 rules -> v2.0+
   - If it has 8 rules -> v1.0
3. Report: "Detected version: {current_version}"

### Step 2 - Validate Compatibility
1. Compare current version with target version
2. If it is an upgrade (e.g., 1.0 -> 2.0):
   - List breaking changes between versions
   - Verify the project meets the new version prerequisites
3. If it is a downgrade -> **WARN**: "Downgrades are not officially supported. Continue? [y/N]"
4. If there are no breaking changes -> "Compatible migration, no critical changes"

### Step 3 - Automatic Backup (BLOCKING - Rule #10)
1. Run `backup.py create --root . --type full --json` before modifying `.quinoto-spec/`.
2. Pass the explicit `--store` if the project uses an external store.
3. Verify the backup with `backup.py verify --backup BACKUP_ID --json`; do not continue if it fails.
4. Report the ID, path, file count, and verified hashes.
5. Do not manually copy `.quinoto-spec/` and do not delete the store during migration.

### Step 4 - Run Migration
Depending on the target version, apply the necessary changes:

**Migration v1.0 -> v2.0:**
- Add `agents/` directory with 9 pre-configured agents
- Update `quinotospec-rules.md` with 4 new rules (#9-#12)
- Rename skill `generate-github-branch` -> `quinotospec-generate-github-branch`
- Add new skills: search, stats, diff, sync
- Add new workflows: migrate, backup, export, import
- Update `AGENTS.md` with new agents section

**Migration v2.0 -> v2.1:**
- Update modified workflows
- Add new skills if applicable
- Update rules if they changed

### Step 5 - Post-Migration Validation
1. Run `quinotospec-validate --full`
2. Run `./tests/run-all-tests.sh` if it exists
3. Verify all critical files exist
4. Report result:
   - If all passes: "Migration successful to v{target_version}"
   - If something fails: List errors and suggest corrections

### Step 6 - Update Version
1. Create/update `.quinoto-spec/.version` with the new version
2. Update `manifest.json` if it exists

## Expected Output

- Verified backup in external store with `BACKUP_ID`
- `.quinoto-spec/` structure updated to the new version
- `.version` file updated
- Changelog entry documenting the migration

## Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| Version not detected | No .version file | Specify version manually with --from |
| Backup failed | Insufficient permissions | Check write permissions |
| Post-migration validation failed | Unresolved breaking change | Review validation report and fix manually |
| Merge conflicts | Locally modified files | Resolve conflicts manually or use --force-overwrite |

## Examples

### Standard Migration
```
@quinotospec.migrate --to 2.0.0
```

### Migration with Specific Source Version
```
@quinotospec.migrate --from 1.0.0 --to 2.0.0
```

### Dry-Run Migration (Verification Only)
```
@quinotospec.migrate --to 2.0.0 --dry-run
```

**MANDATORY Final Instruction (Changelog):**
Once the migration is completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Migration: v{from} -> v{to}
- **Summary**: QuinotoSpec structure migrated from v{from} to v{to}. Backup at {path}. {N} files updated.
