---
name: quinotospec-conflict-detector
description: Detects conflicts and scope overlaps between a new proposal and existing active proposals (same files, services, domains or flows).
---

# Skill: Conflict Detector

Analyzes a new or in-progress proposal and detects potential conflicts with other active proposals in `.quinoto-spec/proposals/`. Useful before creating a proposal or during sprint planning.

## Execution Instructions

### Step 1 - Receive input

Receive one of:
- `--proposal-slug {{SLUG}}`: analyzes an existing proposal against the others
- `--proposal-description "{{DESCRIPTION}}"`: analyzes a future proposal against active ones (pre-creation mode)
- `--all`: analyzes all active proposals against each other (global audit mode)

### Step 2 - Collect active proposals

1. List all folders in `.quinoto-spec/proposals/` (excluding `_archived/`)
2. For each active proposal, read `proposal.md` and extract:
   - **Affected Services** (initial metadata)
   - **New/modified files** ("System Impact" section)
   - **Domains/flows** ("Architecture and Technical Design" section)
   - **Priority** and **Status**

### Step 3 - Detect conflicts

Compare the target proposal against each active proposal (or all against all in `--all` mode):

| Level | Condition | Severity |
|-------|-----------|----------|
| **CRITICAL** | Same files AND same service | 🔴 Blocking |
| **HIGH** | Same service, different files | 🟠 Review order |
| **MEDIUM** | Same flows/domains, different services | 🟡 Coordinate |
| **LOW** | Same type of change (e.g. two refactors) | 🟢 Informational |

### Step 4 - Generate report

Report format:

```
Conflict Detector — {{PROPOSAL_SLUG or "Global Analysis"}}
────────────────────────────────────────────────────────

🔴 CRITICAL ({{N}})
| Proposal A | Proposal B | Conflict |
| auth-jwt    | auth-refresh | File: auth-service/token.go |

🟠 HIGH ({{N}})
| Proposal A | Proposal B | Conflict |
| pay-v2      | pay-refund   | Service: payment-service |

🟡 MEDIUM ({{N}})
| Proposal A | Proposal B | Conflict |
| notif-email | notif-push   | Domain: notifications |

🟢 LOW ({{N}})
| Proposal A | Proposal B | Observation |
| refactor-db | refactor-api | Both are refactors |

────────────────────────────────────────────────────────
Total: {{N}} conflicts | {{CRITICAL_COUNT}} critical
```

### Step 5 - Recommendations

If there are critical or high conflicts:
1. Suggest implementation order (which first, which after)
2. If possible, suggest merging proposals that address the same problem
3. If there is a file conflict, suggest extracting shared code to a common module

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--proposal-slug {{SLUG}}` | Analyze a specific proposal against the others |
| `--proposal-description "..."` | Analyze a future proposal description |
| `--all` | Analyze all proposals against each other |
| `--min-level {{LEVEL}}` | Filter by minimum level (CRITICAL, HIGH, MEDIUM, LOW) |
| `--json` | JSON output for consumption by other skills |

## Examples

```
@quinotospec-conflict-detector --proposal-slug auth-jwt
@quinotospec-conflict-detector --proposal-description "Add refresh token to auth-service"
@quinotospec-conflict-detector --all --min-level HIGH
@quinotospec-conflict-detector --all --json
```

## Integration

This skill is automatically called by:
- `@quinotospec.create-proposal`: before generating the proposal, to document conflicts at the start
- `@quinotospec.sprint.plan`: to avoid scheduling conflicting proposals in the same sprint

## Notes

- Only analyzes proposals in status `🟡 Proposal` or `🟢 In Progress` (not `✅ Completed` or archived)
- If there is no discovery, warn but continue (service/architecture context is lost)
- Files are compared by exact relative path
