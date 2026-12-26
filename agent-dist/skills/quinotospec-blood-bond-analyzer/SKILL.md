---
name: quinotospec-blood-bond-analyzer
description: Analyzes developer's historical patterns for Blood-Bond
---

# Skill: QuinotoSpec Blood-Bond Analyzer

Collects and processes historical project data to extract developer work patterns.

## Data Sources

Reads the following files to build the analysis:

| Source | Location |
|--------|----------|
| Changelog | `.quinoto-spec/changelog/` (v2) or `.quinoto-spec/quinoto-spec-changelog.md` (v1 legacy) |
| Prefix Registry | `.quinoto-spec/prefix-registry.md` |
| Proposals | `.quinoto-spec/proposals/*/proposal.md` |
| User Stories | `.quinoto-spec/proposals/*/user-stories.md` |
| Tasks | `.quinoto-spec/proposals/*/*_tasks.md` |
| Discovery | `.quinoto-spec/discovery/01-stack-profile.md` |

## Patterns to Detect

### 1. TEMPORAL PATTERN
- Most active day of the week
- Time of day (if available)
- Work frequency (daily, weekly, sprint-based)
- Days since last activity

### 2. CATEGORY PATTERN
- Top most-used prefixes (AUTH, API, DB, etc.)
- Percentage distribution of work by area
- Context switch rate

### 3. SEQUENTIAL PATTERN
- Common prefix sequences (e.g.: AUTH → REWA → INTE)
- Detected dependencies between areas
- Natural implementation order

### 4. PROGRESS PATTERN
- Tasks completed per session (velocity)
- Stagnant proposals (>14 days without progress)
- Stories with started but incomplete work
- Average task completion time

### 5. SPRINT PATTERN
- Typical sprint duration
- Completion pace
- Estimated capacity (tasks per sprint)

## Analysis Algorithm

### Step 1 — Changelog Collection
1. Run `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json`.
2. Use the normalized output for date, title, canonical IDs and summary.
3. Calculate days since last activity.

### Step 2 — Prefix Analysis
1. Read `.quinoto-spec/prefix-registry.md`
2. Count frequency of each used prefix
3. Sort by descending frequency

### Step 3 — Sequence Detection
1. For each changelog entry, extract the prefix from the TASK_ID (e.g.: TSK-AUTH-a1b2-001 → AUTH-a1b2)
2. Build sequences of 2-3 consecutive prefixes
3. Detect if there are repeated patterns

### Step 4 — Progress Analysis
1. Scan task files to count:
   - Total tasks
   - Completed tasks (`[x]`)
   - Pending tasks (`[ ]`)
2. Calculate completion percentage per proposal
3. Identify proposals without recent progress

### Step 5 — Cold Start Validation
- If changelog has fewer than 5 entries → cold start mode
- Generate `cold_start: true` in output

## Output

Generates `.quinoto-spec/blood-bond/analysis.json`:

```json
{
  "timestamp": "YYYY-MM-DDTHH:MM:SSZ",
  "cold_start": false,
  "days_since_last_activity": 3,
  "temporal_pattern": {
    "most_active_day": "Tuesday",
    "typical_session_duration": "2-3 hours",
    "work_frequency": "weekly"
  },
  "category_pattern": {
    "top_prefixes": ["AUTH", "API", "DB"],
    "distribution": { "AUTH": 45, "API": 30, "DB": 15, "OTHER": 10 },
    "context_switch_rate": "low"
  },
  "sequential_pattern": {
    "common_sequences": [["AUTH", "REWA"], ["API", "INTE"]],
    "detected_dependencies": { "AUTH": ["REWA"] }
  },
  "progress_pattern": {
    "avg_tasks_per_session": 3,
    "total_tasks": 45,
    "completed_tasks": 30,
    "pending_tasks": 15,
    "completion_rate": 67,
    "stagnant_proposals": ["legacy-auth"],
    "in_progress_us": ["US-AUTH-01"]
  },
  "sprint_pattern": {
    "typical_duration_weeks": 2,
    "capacity_tasks_per_sprint": 15,
    "current_velocity": "high"
  }
}
```

## Error Handling

- If `.quinoto-spec/` does not exist → create directory
- If changelog is empty → cold_start: true
- If no prefix registry → use only prefixes inferred from TASK_IDs

## Flags

| Flag | Description |
|------|-------------|
| `--force` | Force re-analysis even if analysis.json exists |
| `--output` | Custom output path (default: `.quinoto-spec/blood-bond/analysis.json`) |
