---
name: quinotospec-sync
description: Synchronizes state between multiple QuinotoSpec projects, detects conflicts and generates consistency reports.
---

# Skill: quinotospec-sync

Synchronizes and validates consistency between multiple projects using QuinotoSpec. Designed for multi-service architectures where proposals may affect multiple repositories.

## Execution Instructions

### Step 1 - Identify Projects
Receives the following parameters:
- `--projects`: Comma-separated list of project paths
- `--scope`: Sync scope (`proposals`, `discovery`, `all`) (default: `proposals`)
- `--mode`: Operation mode (`check`, `sync`, `report`) (default: `check`)
- `--prefix`: Filter by proposal prefix (e.g. `AUTH` to sync only auth proposals)

### Step 2 - Check Mode (Conflict Detection)
For each specified project:
1. Read `.quinoto-spec/proposals/` and list active proposals
2. For each active proposal, extract:
   - Prefix and slug
   - Files it modifies ("Affected Files" section)
   - Services it affects ("Affected Services" section)
3. Cross-reference information between projects:
   - Detect proposals with the same prefix in different projects
   - Detect files modified in multiple projects
   - Detect services affected by proposals in different projects
4. Generate conflict report:
   - Scope conflicts (same domain in 2 proposals)
   - File conflicts (same file modified in 2 proposals)
   - Circular dependencies (Project A depends on B, B depends on A)

### Step 3 - Sync Mode (Synchronization)
1. For each proposal that exists in multiple projects:
   - Compare versions (use most recent timestamp as source of truth)
   - Identify differences in user stories and tasks
   - Generate synchronization plan
2. Execute synchronization:
   - Update proposals in outdated projects
   - Preserve local changes if compatible
   - Report conflicts requiring manual resolution

### Step 4 - Report Mode (Consistency Report)
Generate a global consistency report:
- State of each project (discovery up to date? active proposals?)
- Proposals shared between projects
- Inter-project dependencies
- Synchronization recommendations

## Examples

### Conflict Check
```
/quinotospec-sync --projects ../auth-service,../payment-service,../user-service --mode check
```

### Sync Auth Proposals
```
/quinotospec-sync --projects ../auth-service,../api-gateway --prefix AUTH --mode sync
```

### Global Consistency Report
```
/quinotospec-sync --projects ../service-a,../service-b,../service-c --mode report
```

### Discovery Only
```
/quinotospec-sync --projects ../frontend,../backend --scope discovery --mode check
```

## Parameters

| Parameter | Description | Required | Default |
|-----------|-------------|----------|---------|
| `--projects` | Project paths (comma-separated) | Yes | N/A |
| `--scope` | Scope (proposals, discovery, all) | No | proposals |
| `--mode` | Mode (check, sync, report) | No | check |
| `--prefix` | Filter by proposal prefix | No | N/A |
| `--output` | Format (text, json) | No | text |

## Conflict Report Format

```
╔══════════════════════════════════════════════════════╗
║   QuinotoSpec Sync - Conflict Report                 ║
╠══════════════════════════════════════════════════════╣
║                                                      ║
║  Projects analyzed: 3                                ║
║  ─────────────────────────────────────────           ║
║                                                      ║
║  ❌ CONFLICTS DETECTED: 2                            ║
║                                                      ║
║  1. Scope Conflict                                   ║
║     Prefix: AUTH                                     ║
║     Project A: auth-service (proposal: auth-jwt)     ║
║     Project B: api-gateway (proposal: auth-refresh)  ║
║     Conflict: Both modify auth middleware            ║
║                                                      ║
║  2. File Conflict                                    ║
║     File: src/middleware/auth.ts                     ║
║     Project A: auth-service (TSK-AUTH-003)           ║
║     Project B: api-gateway (TSK-GATE-001)            ║
║                                                      ║
║  ⚠️  DEPENDENCIES: 1                                 ║
║     payment-service → auth-service (token validation) ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
```

## Important Notes

- All projects must have `.quinoto-spec/` initialized
- `sync` mode can modify files in target projects: confirm before executing
- File conflicts are the most critical: they require manual resolution
- `check` mode is safe (read-only) and can be run frequently
- For projects in different repos, paths must be accessible from the current directory
- Run `quinotospec-update-changelog` in each project after sync
