---
name: quinotospec-artifact-engine
description: Computes the artifact DAG state based on the YAML schema — determines which artifacts are ready, blocked or completed
---

# Artifact Dependency Graph Engine

## Overview

Reads `.quinoto-spec/schema.yaml` and computes the state of each artifact for a given proposal, based on file existence in the filesystem and dependencies declared in the schema.

Before evaluating lifecycle states, consult `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json`. The DAG states `done/ready/blocked` are distinct from the `proposed/in_progress/completed/archived` states of the proposal contract.

**Core principle:** Dependencies are enablers, not gates. Knowing what is ready helps decide what to do — it does not force an order.

## Operation Modes

| Mode | Flag | Output |
|------|------|--------|
| **Status** | `--status --change <slug>` | Artifact states: done/ready/blocked |
| **Instructions** | `--instructions <artifact> --change <slug>` | Enriched instructions for generating an artifact |
| **Validate** | `--validate --change <slug>` | Validates no artifacts were created without dependencies |
| **List ready** | `--ready --change <slug>` | Lists only artifacts ready to create |
| **List blocked** | `--blocked --change <slug>` | Lists blocked artifacts and why |

---

## Step 1 — Load Schema

1. Search for schema in priority order:
   - `.quinoto-spec/schema.yaml` (local project, customized)
   - `agent-dist/templates/schema-template.yaml` (package default)
2. If none is found, report error and stop.
3. Parse YAML: extract `artifacts`, `apply`, `phases`, `validation`.

---

## Step 2 — Resolve Proposal Slug

1. If `--change <slug>` was passed, use that slug.
2. If not, search for active proposals in `.quinoto-spec/proposals/`:
   - If there is only one → use it.
   - If there are several → list them and ask to specify with `--change`.
   - If there are none → report and stop.

---

## Step 3 — Compute DAG State

For each artifact defined in the schema:

### 3a — Determine existence (filesystem check)

Resolve the `generates` glob by replacing `{slug}` with the proposal slug:

| Artifact | Resolved Path |
|----------|---------------|
| proposal | `.quinoto-spec/proposals/{slug}/proposal.md` |
| delta-specs | `.quinoto-spec/proposals/{slug}/delta-specs/**/*.md` |
| design | `.quinoto-spec/proposals/{slug}/design.md` |
| user-stories | `.quinoto-spec/proposals/{slug}/user-stories.md` |
| tasks | `.quinoto-spec/proposals/{slug}/*_tasks.md` |

- If the file/directory exists → base state: `done`
- If it doesn't exist → base state: `pending`

### 3b — Check dependencies

For artifacts in `pending` state:
- Review the `requires` list
- If ALL dependencies are `done` → final state: `ready`
- If ANY dependency is `pending` or missing → final state: `blocked`
  - List which dependencies are missing

### 3c — Optional artifacts

If an artifact has `optional: true`:
- If it doesn't exist, it doesn't block its dependents
- It is shown as `optional` in the status
- It is omitted from the blocking calculation for artifacts that depend on it

---

## Step 4 — Topological Sort

Sort artifacts respecting the dependency DAG:

```
Suggested creation order (topological sort):
  1. constitution [optional]
  2. discovery [optional]
  3. proposal
  4. delta-specs  |  design   (parallel)
  5. user-stories
  6. tasks
  7. apply
```

---

## Step 5 — Generate Output

### Status mode (`--status`)

```markdown
## Artifact Status — {slug}

| Artifact | State | Dependencies |
|----------|-------|-------------|
| proposal | ✅ done | — |
| delta-specs | ✅ done | ✅ proposal |
| design | ⏳ ready | ✅ proposal |
| user-stories | 🔒 blocked | ❌ design (pending) |
| tasks | 🔒 blocked | ❌ user-stories (blocked) |

**Ready to create:** design
**Blocked:** user-stories (waiting: design), tasks (waiting: user-stories)
**Progress:** 2/7 artifacts completed
```

### Instructions mode (`--instructions <artifact>`)

Returns enriched instructions combining:
1. `instruction` from the schema for that artifact
2. Template path (if exists)
3. Project context from `.quinoto-spec/config.yaml` (if exists)
4. Content of dependency artifacts (so the agent has context)

### Validate mode (`--validate`)

```
✓ proposal: exists, dependencies satisfied
✓ delta-specs: exists, dependencies satisfied
⚠ design: does NOT exist but user-stories was already created — out of order
❌ tasks: exists but user-stories does NOT exist — missing dependency
```

---

## Step 6 — Error Handling

| Error | Action |
|-------|--------|
| YAML schema not found | Report searched paths, suggest `@quinotospec.schema-fork` |
| Malformed YAML schema | Report parse error, show line |
| Slug not found | List available active proposals |
| Artifact not defined in schema | Report known valid artifacts |
| Circular dependency | Detect and report cycle |

---

## Integration with Other Components

### With `quinotospec.status`
The `@quinotospec.status` workflow invokes this engine with `--status` for each active proposal and adds the artifact state table to the dashboard.

### With `quinotospec_help`
The `quinotospec-help` skill invokes the engine with `--ready` to suggest the next artifact to create.

### With `quinotospec.suggest-next`
The `quinotospec-suggest-next` skill uses the engine with `--instructions` to get context when suggesting the next task.

---

## Examples

```
# View artifact states of a proposal
Skill: quinotospec-artifact-engine --status --change rewards-stabilization

# See which artifacts are ready
Skill: quinotospec-artifact-engine --ready --change rewards-stabilization

# Get instructions for creating design
Skill: quinotospec-artifact-engine --instructions design --change rewards-stabilization

# Validate DAG consistency
Skill: quinotospec-artifact-engine --validate --change rewards-stabilization
```
