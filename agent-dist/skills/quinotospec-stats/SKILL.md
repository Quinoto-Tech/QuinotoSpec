---
name: quinotospec-stats
description: Generates statistics and productivity metrics for the QuinotoSpec project, including completed tasks, average time and trends.
---

# Skill: quinotospec-stats

Generates statistical reports on QuinotoSpec usage in the project. Useful for retrospectives, team metrics and productivity tracking.

## Execution Instructions

### Step 1 - Gather Data
Read the following files to extract metrics:
1. `.quinoto-spec/changelog/` (v2) or `.quinoto-spec/quinoto-spec-changelog.md` (v1 legacy) - Action history
2. `.quinoto-spec/proposals/*/proposal.md` - Proposals and their states
3. `.quinoto-spec/proposals/*/*_tasks.md` - Tasks and their completion status
4. `.quinoto-spec/proposals/*/user-stories.md` - User stories
5. `.quinoto-spec/prefix-registry.md` - Registered prefixes
6. Use `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json` as a normalized source.

### Step 2 - Calculate Metrics
Calculate the following metrics:

**Proposal Metrics:**
- Total proposals (active, completed, archived)
- Average completion time (from creation to completed)
- Proposals per month (trend)

**Task Metrics:**
- Total tasks (pending, in progress, completed)
- Completion rate (% of completed tasks vs total)
- Tasks completed per week
- Average time per task

**User Story Metrics:**
- Total user stories
- Completed vs pending stories
- Average tasks per story

**Activity Metrics:**
- Actions recorded in changelog (by type)
- Day/week with most activity
- Current activity streak (consecutive days)

### Step 3 - Generate Report
Format the report according to the requested mode:
- **Summary mode**: Quick view with key metrics
- **Full mode**: Complete report with all metrics
- **JSON mode**: JSON output for integration with external tools

## Examples

### Quick Summary
```
/quinotospec-stats
```

### Full Report
```
/quinotospec-stats --mode full
```

### Metrics for a Period
```
/quinotospec-stats --since 2026-01-01 --until 2026-03-31
```

### JSON Output
```
/quinotospec-stats --output json
```

## Parameters

| Parameter | Description | Required | Default |
|-----------|-------------|----------|---------|
| `--mode` | Report mode (summary, full) | No | summary |
| `--since` | Start date (YYYY-MM-DD) | No | N/A |
| `--until` | End date (YYYY-MM-DD) | No | N/A |
| `--output` | Format (text, json) | No | text |
| `--proposal` | Filter by proposal slug | No | N/A |

## Report Format (Summary)

```
╔══════════════════════════════════════════╗
║   QuinotoSpec Stats - Summary            ║
╠══════════════════════════════════════════╣
║  Proposals:   12 (8 completed, 4 active)  ║
║  Tasks:       87 (72 completed, 83%)    ║
║  Stories:     24 (20 completed)          ║
║  Activity:    156 changelog actions      ║
║  Streak:      5 consecutive days         ║
║  Avg/task:    ~15 min                    ║
╚══════════════════════════════════════════╝
```

## Important Notes

- If there is not enough data, report metrics as "N/A"
- Time metrics are calculated from timestamps in the changelog
- JSON mode is compatible with external BI tools
- Run `quinotospec-update-changelog` after generating the report
