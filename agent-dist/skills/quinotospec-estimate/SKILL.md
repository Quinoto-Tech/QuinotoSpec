---
name: quinotospec-estimate
description: Estimates the complexity and effort of a proposal by analyzing affected services, files, change type and risks. Supports comparison against actual results.
---

# Skill: Estimate

Calculates a complexity estimation for a QuinotoSpec proposal based on objective metrics extracted from `proposal.md`. Useful for sprint planning and prioritization.

## Execution Instructions

### Step 1 - Receive input

Receive one of:
- `--proposal-slug {{SLUG}}`: reads the existing `proposal.md` and estimates
- `--from-description "{{TEXT}}"`: estimates from a free-form description (quick mode, less accurate)
- `--compare --proposal-slug {{SLUG}}`: compares estimation vs actual result (requires changelog)

### Step 2 - Extract factors from proposal.md

From the `proposal.md` file, extract:

| Factor | Section | Weight |
|--------|---------|--------|
| Affected services | Metadata → `**Affected Services**` | +1 per service |
| Modified files | `**System Impact**` → existing files listed | +0.5 per file |
| New files | `**System Impact**` → files to create | +1 per file |
| New dependencies | `**System Impact**` → tooling/libs mentioned | +0.5 per dependency |
| Plan phases | `**Implementation Plan**` → rows in table | +0.5 per phase |
| High risks | `**Risks and Mitigations**` → risks with High impact | +1 per high risk |
| Change type | Infer from `**Executive Summary**` and `**Current Problem**` | See table below |

### Step 3 - Weight by change type

| Type | Extra weight | Reason |
|------|-------------|--------|
| New feature | +0 | Baseline |
| Improvement/enhancement | +0.5 | Requires understanding existing code |
| Bugfix | +1 | Requires debugging + regression tests |
| Refactor | +2 | High regression risk, no visible changes |
| Migration | +3 | Maximum risk, backward compatibility |
| Breaking change | +2 | Impact on consumers |

### Step 4 - Calculate score and complexity

```
SCORE = sum of all factors (services + files + dependencies + phases + risks + type)

Scale:
  SCORE 1-5   → Complexity: Low     → ~1-3 days
  SCORE 6-12  → Complexity: Medium  → ~3-8 days
  SCORE 13+   → Complexity: High    → ~8-20 days
```

If proposal.md already declares a `**Complexity**`, compare with the calculated estimation. If there is a discrepancy > 1 level, warn:
```
⚠️ Declared complexity: {{DECLARED}} | Estimated: {{CALCULATED}}
The estimation differs significantly. Review?
```

### Step 5 - Comparison mode (--compare)

If using `--compare`:
1. Read `proposal.md` to get the original estimation
2. Run `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json` and search for related entries.
3. Extract `time_saved` from the normalized output, accepting both `Tiempo Ahorrado` and `Time Saved`.
4. Compare estimated time vs actual time
5. Calculate accuracy: `(actual / estimated) * 100`
6. Report:

```
Comparison — {{PROPOSAL_SLUG}}
────────────────────────────────
Estimated complexity:  {{ESTIMATED}} (~{{N}} days)
Actual complexity:     AI Time: {{T_AI}} / Human Time: {{T_HUMAN}}
Accuracy:              {{ACCURACY}}%
────────────────────────────────
```

### Output

```json
{
  "proposal_slug": "auth-jwt",
  "estimated_complexity": "Medium",
  "score": 9.5,
  "estimated_days": "3-8",
  "breakdown": {
    "affected_services": 2,
    "modified_files": 4,
    "new_files": 2,
    "new_dependencies": 1,
    "phases": 3,
    "high_risks": 1,
    "change_type": "New feature"
  }
}
```

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--proposal-slug {{SLUG}}` | Estimate from existing proposal.md |
| `--from-description "..."` | Quick estimation from free text |
| `--compare` | Compare estimation vs actual changelog time |
| `--json` | JSON output format |
| `--brief` | Complexity and score only, no breakdown |

## Examples

```
@quinotospec-estimate --proposal-slug auth-jwt
@quinotospec-estimate --proposal-slug auth-jwt --json
@quinotospec-estimate --from-description "Add JWT login to auth-service, modify gateway and create sessions table"
@quinotospec-estimate --compare --proposal-slug pay-v2
```

## Integration

This skill is automatically called by:
- `@quinotospec.sprint.plan`: to estimate sprint capacity
- `@quinotospec.create-proposal`: can be used to validate declared complexity

## Notes

- The estimation is indicative. Human factors (developer experience, interruptions) are not modeled.
- In `--from-description` mode, accuracy is lower (no concrete files or phases).
- The `--compare` mode requires the changelog to have entries with `**Time Saved**`.
