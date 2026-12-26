---
name: quinotospec-retrospective
description: Generates a project retrospective by analyzing completed proposals, time metrics, and work patterns. Identifies what worked well and what to improve in the QuinotoSpec workflow.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.retrospective` command delegates here by file.

Objective: learn from completed proposals to improve methodology adoption, estimation accuracy, and process quality.

## Output language

All retrospective content (findings, metrics analysis, recommendations, patterns) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

## Preconditions

- `.quinoto-spec/proposals/_archived/` must contain at least 1 archived proposal.
- Changelog must exist (v1 in `.quinoto-spec/quinoto-spec-changelog.md` or v2 in `.quinoto-spec/changelog/`).
- If there are no archived proposals, the workflow shows a message and suggests completing a proposal first.

---

### Step 1 — Collect data from completed proposals

1. List all folders in `.quinoto-spec/proposals/_archived/`.
2. For each archived proposal, read `proposal.md` and extract:
   - **Title**, **Priority**, **Complexity**
   - **Affected Services**
   - **Status** (must be `✅ Completed` or `🔴 Archived`)
3. Count the total completed proposals in the period.

### Step 2 — Extract metrics from changelog

1. Run `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json` to get normalized v1/v2 entries.
2. For each archived proposal, filter its entries from the resulting JSON.
3. Extract from each entry:
   - `**Time Saved**: ~{Human Time} (AI: {AI Time} vs Human: {Human Time})`
4. Calculate aggregated metrics:

| Metric | Calculation |
|---------|-------------|
| Total time saved | Sum of all `Human Time` |
| Average velocity | Completed tasks / days in period |
| Estimation accuracy | % of tasks where estimated ≈ actual |
| Proposals per month | Absolute count |

### Step 3 — Identify patterns

1. **Most modified files**: group by file, count frequency.
2. **Most impacted services**: group by service, count frequency.
3. **Most frequent change types**: feature vs bugfix vs refactor.
4. **Tasks with rollback**: search changelog entries mentioning "rollback" or "revert".
5. **Tasks with highest time saved**: top 3 by `Human Time`.

### Step 4 — Request qualitative input (optional)

If NOT using `--quick`, ask the user 3 questions:

1. *"What worked well in this cycle?"*
2. *"What would you improve about the QuinotoSpec workflow?"*
3. *"What obstacles did you encounter?"*

### Step 5 — Generate retrospective document

Create `.quinoto-spec/retrospective-{{YYYY-MM-DD}}.md` with the following structure:

```markdown
# Retrospective — {{YYYY-MM-DD}}

## 📊 Period Metrics

| Metric | Value |
|---------|-------|
| Completed proposals | {{N}} |
| Total time saved by AI | {{TOTAL}} |
| Average velocity (tasks/week) | {{VEL}} |
| Estimation accuracy | {{PREC}}% |

## ✅ What Worked Well

{{USER_INPUT}}

## 🔧 What to Improve

{{USER_INPUT}}

## 🚧 Obstacles

{{USER_INPUT}}

## 📈 Detected Patterns

### Most modified files
| File | Frequency |
|---------|------------|

### Most impacted services
| Service | Frequency |
|----------|------------|

### Change types
| Type | Count |
|------|----------|

### Top 3 — Highest time saved
| Proposal | Human Time | AI Time |
|-----------|--------------|-----------|

## 🎯 Action Items

- [ ] Action 1
- [ ] Action 2
- [ ] Action 3
```

### Step 6 — Suggest action items

Based on detected patterns, suggest 3-5 concrete actions. Examples:
- "The `auth-service` service was modified in 60% of proposals → consider preventive refactor."
- "Estimation was inaccurate in 40% of cases → review `quinotospec-estimate` criteria."
- "3 tasks required rollback → reinforce pre-merge tests."

### Step 7 — Changelog (MANDATORY)

Run the `quinotospec-update-changelog` skill.
- **Action Title**: Retrospective Generated: {{YYYY-MM-DD}}
- **Summary**: Generated retrospective with {{N}} proposals analyzed. Total time saved: {{TOTAL}}.

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--period 7d` | Last 7 days |
| `--period 30d` | Last 30 days |
| `--period sprint` | Since the last created sprint |
| `--quick` | Metrics only, no qualitative user input |

## Examples

```
@quinotospec.retrospective
@quinotospec.retrospective --period 30d
@quinotospec.retrospective --quick
```
