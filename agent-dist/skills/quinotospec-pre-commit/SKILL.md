---
name: quinotospec-pre-commit
description: Quick pre-commit check that runs stack tests + syntax validation + rules enforcement
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.pre-commit` command delegates here by file.

# Skill: Pre Commit

Objective: run a quick pre-commit verification before pushing or creating a PR. It doesn't replace full CI, but catches common problems before they reach the repo.

## Instructions

### Step 1 - Run stack tests

1. Read `.quinoto-spec/discovery/01-stack-profile.md` to identify the project's test command.
2. Execute the test command. If it fails, report the broken tests and stop the workflow.
3. If there's no discovery or the test command isn't defined, show a warning and continue.

### Step 2 - Validate QuinotoSpec syntax

1. Run `quinotospec-syntax-validate --type all`.
2. If there are syntax errors, list them. Don't block the commit, but warn.

### Step 3 - Enforce rules

1. Run `quinotospec-rules-enforce` in `warning` mode (not `strict`).
2. If rule violations are detected, list them as warnings.

### Step 4 - Summary

Display a summary with the format:

```
Pre-commit Check ─────────────────────────────
Tests:            ✅ passed / ❌ failed / ⚠️ not configured
Syntax:           ✅ OK / ⚠️ {N} warnings
Rules:            ✅ OK / ⚠️ {N} violations
──────────────────────────────────────────────
```

If tests failed, recommend not committing until they pass.
If there are only syntax or rule warnings, the commit can proceed.

## Modes

- **Default**: Runs all 3 steps fully.
- **`--quick`**: Only runs tests (skips syntax validation and rules). Useful when QuinotoSpec files didn't change.
- **`--skip-tests`**: Skips stack tests. Useful when only documentation or configuration files were modified.

## Preconditions

- `.quinoto-spec/discovery/` must exist (run `@quinotospec.discovery` first).
- If discovery doesn't exist, the workflow shows a warning and only runs syntax validation + rules.
