---
name: quinotospec-cleanup
description: Cleans up stale branches, temporary scripts and inactive proposals. Dry-run mode by default — never deletes without confirmation.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.cleanup` command delegates here by file.

# Skill: Cleanup

Objective: remove accumulated artifacts that are no longer needed: merged branches, old temporary scripts and inactive proposals.

**Safety rule**: this workflow NEVER deletes without first showing what will be removed and asking for explicit confirmation. The default mode is `--dry-run`.

## Preconditions

- `.quinoto-spec/` must exist.
- Git must be available for branch cleanup.

---

### Step 1 — Detect stale branches

1. Run `git branch --merged` and filter:
   - Exclude `main`, `master`, `develop`, `staging`, `production`
   - Include branches matching the `feature/` or `bugfix/` pattern
2. If no stale branches, report and continue.

### Step 2 — Detect temporary scripts

1. Search in `.quinoto-spec/scripts/` for files matching pattern `temp_*.*` (`.py`, `.sh`, `.js`, `.ts`).
2. For each script, check modification date.
3. Filter scripts older than 7 days.
4. If `--keep-scripts` is not used, mark them for cleanup.

### Step 3 — Detect stale proposals

1. List active folders in `.quinoto-spec/proposals/` (excluding `_archived/`).
2. For each proposal:
   - Check `**Status:**` in `proposal.md`
   - Search changelog entries using `@quinotospec.changelog-view --prefix {{PREFIX}} --json` (auto-detects v1/v2 format)
3. Mark as stale if:
   - No changelog entries for > 30 days
   - No completed tasks (`[x]`)
   - Status is still `🟡 Proposal`

**IMPORTANT**: stale proposals are suggested for **archiving**, not deletion.

### Step 4 — Show summary (dry-run)

Show the user what will be cleaned:

```
Cleanup Plan ──────────────────────────────────────
Stale branches:     {{N}}  → git branch -d ...
Temp scripts (>7d): {{M}}  → rm .quinoto-spec/scripts/temp_*
Stale proposals:    {{P}}  → Move to _archived/
──────────────────────────────────────────────────
Proceed with cleanup? (yes/no)
```

### Step 5 — Execute cleanup

Only if the user confirms "yes":

1. **Branches**: `git branch -d {{branch}}` for each one.
2. **Scripts**: `rm` for each temporary script.
3. **Stale proposals**: move folder to `_archived/` and update `**Status:**` to `🔴 Archived`.

If a branch cannot be deleted (not fully merged), use `-D` only with additional confirmation.

### Step 6 — Post-cleanup summary

```
Cleanup Complete ─────────────────────────────────
Branches removed:    {{N}}
Scripts removed:     {{M}}
Proposals archived:  {{P}}
Space freed:         {{SIZE}}
──────────────────────────────────────────────────
```

### Step 7 — Changelog (MANDATORY)

Run the `quinotospec-update-changelog` skill.
- **Action Title**: Cleanup: {{N}} branches, {{M}} scripts, {{P}} proposals
- **Summary**: Removed {{N}} stale branches, {{M}} temporary scripts (>7 days) and archived {{P}} inactive proposals.

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--dry-run` | (Default) Only show what would be cleaned, without executing |
| `--force` | Execute without asking for confirmation |
| `--keep-scripts` | Do not touch temporary scripts |
| `--skip-branches` | Do not touch git branches |
| `--older-than {{N}}` | Only clean artifacts > N days old (default: 7 for scripts, 30 for proposals) |

## Examples

```
@quinotospec.cleanup
@quinotospec.cleanup --force
@quinotospec.cleanup --keep-scripts
@quinotospec.cleanup --older-than 14
```
