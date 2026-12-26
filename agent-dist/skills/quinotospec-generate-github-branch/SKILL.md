---
name: quinotospec-generate-github-branch
description: Create a new feature branch following the QuinotoSpec naming convention.
---

# Skill: Generate GitHub Branch

Use this skill to create a Git branch linked to a technical task (`TSK-XXX`) or user story (`US-XXX`).

**IMPORTANT**: Before running this skill, you MUST confirm with the user that they agree to create a new branch. If the user does not confirm, do not run the skill.

## Execution Instructions

### 1. Check working directory status

```bash
git status
```

If there are uncommitted changes unrelated to the current task, notify the user before continuing.

### 2. Identify the base branch

- By default, create the branch from `main` or `develop` (whichever exists in the repo).
- Check which is the main branch with:

```bash
git remote show origin | grep 'HEAD branch'
```

### 3. Create the branch with naming convention

The branch name must follow the format:
```
feature/{{TASK_ID}}-short-description-in-kebab-case
```

Examples:
- `feature/TSK-AUTH-001-add-login-endpoint`
- `feature/US-PAY-003-checkout-flow`

```bash
git checkout -b feature/{{TASK_ID}}-short-description
```

### 4. Push the branch

```bash
git push -u origin feature/{{TASK_ID}}-short-description
```

## Conventions

- Always kebab-case for the description.
- Always link to the `TASK_ID` or `US_ID` at the beginning of the name.
- Never create branches without the `feature/`, `fix/`, or `chore/` prefix.
