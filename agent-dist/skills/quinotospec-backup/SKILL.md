---
name: quinotospec-backup
description: Create, verify and restore verifiable backups of .quinoto-spec with SHA-256, staging and safe rollback.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.backup` command delegates here by file.

# Skill: Backup

Use the executable engine `backup.py` to protect `.quinoto-spec/` before refactors, migrations and destructive operations.

## Guaranteed properties

- The default store is `.quinoto-spec-backups/`, outside `.quinoto-spec/`.
- Each backup uses `manifest.json` and `payload/` with SHA-256 per file.
- Excludes `backups/`, `mimir/`, caches, `.git/`, secrets and symlinks.
- Creation uses staging and atomic rename; it does not copy the store inside the source.
- `verify` checks size, hash, paths, counts and extra files.
- `restore` requires `--yes`, creates a safety backup and changes the destination via reversible rename.
- `cleanup` is dry-run by default and requires `--yes` to delete.

## Commands

```bash
python3 -B agent-dist/skills/quinotospec-backup/backup.py create --root . --type full --json
python3 -B agent-dist/skills/quinotospec-backup/backup.py create --root . --type incremental --json
python3 -B agent-dist/skills/quinotospec-backup/backup.py list --root . --json
python3 -B agent-dist/skills/quinotospec-backup/backup.py verify --root . --backup BACKUP_ID --json
python3 -B agent-dist/skills/quinotospec-backup/backup.py restore --root . --backup BACKUP_ID --yes --json
python3 -B agent-dist/skills/quinotospec-backup/backup.py cleanup --root . --keep 5 --dry-run --json
```

Use `--store PATH` for an explicit external store. The store must never be inside `.quinoto-spec/`.

## Types

- `full`: complete snapshot of `.quinoto-spec/`.
- `incremental`: new/modified files and list of deleted files compared to the last backup.
- `proposals`: only `proposals/`.
- `discovery`: only `discovery/`.

A partial or incremental restore prepares an external working copy and only applies the indicated scope.

## Confirmation and errors

- A restore without `--yes` ends with an error and does not modify the project.
- An invalid hash, size, manifest or payload ends with a verification error.
- A symlink, secret, unsafe path or invalid store ends with an operational error.
- Do not use `rm -rf` or manually delete backups; use `cleanup` with confirmation.

After a successful operation, run `quinotospec-update-changelog` with the type, ID, file count and verified size.
