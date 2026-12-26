---
name: quinotospec-metrics
description: Calculate and report compliance and productivity metrics for the QuinotoSpec project.
---

# Skill: Quinotospec Metrics

Calculate team compliance metrics against QuinotoSpec rules. Useful for retrospectives and improving adoption.

## Calculated Metrics

### 1. Changelog Compliance

- **Metric**: How many tasks have a changelog entry?
- **Calculation**: (Changelog entries / Total completed tasks) * 100
- **Target**: > 90%

### 2. Prefix Registry Usage

- **Metric**: Do all proposals have a registered prefix?
- **Calculation**: (Proposals with prefix / Total proposals) * 100
- **Target**: 100%

### 3. Product Agreement Adoption

- **Metric**: How many proposals have DoR/DoD defined?
- **Calculation**: (Proposals with Product Agreement / Total proposals) * 100
- **Target**: 100%

### 4. Branch Naming Compliance

- **Metric**: How many branches follow the convention?
- **Calculation**: (Correct branches / Total branches) * 100
- **Target**: > 95%

### 5. Archive Convention Compliance

- **Metric**: Do archived files use `_archived/` and not `__`?
- **Calculation**: Files in `_archived/` / Files with `__` prefix * 100
- **Target**: 100%

### 6. Task Completion Rate

- **Metric**: How many started tasks are completed?
- **Calculation**: (Completed tasks / Started tasks) * 100
- **Target**: > 80%

### 7. Discovery Freshness

- **Metric**: How many discovery files are < 30 days old?
- **Calculation**: (Recent discovery / Total discovery files) * 100
- **Target**: > 70%

## Output

Returns JSON with:

```json
{
  "timestamp": "2024-01-15T10:30:00Z",
  "metrics": {
    "changelog_compliance": { "value": 85, "target": 90, "status": "warning" },
    "prefix_registry_usage": { "value": 100, "target": 100, "status": "ok" },
    "product_agreement_adoption": { "value": 100, "target": 100, "status": "ok" },
    "branch_naming_compliance": { "value": 92, "target": 95, "status": "warning" },
    "archive_convention_compliance": { "value": 100, "target": 100, "status": "ok" },
    "task_completion_rate": { "value": 78, "target": 80, "status": "warning" },
    "discovery_freshness": { "value": 60, "target": 70, "status": "critical" }
  },
  "overall_score": 87,
  "recommendations": [
    "Update discovery - freshness < 70%",
    "Improve task completion rate - currently at 78%"
  ]
}
```

## Usage

```
/metrics --period month --format json
/metrics --dashboard
```
