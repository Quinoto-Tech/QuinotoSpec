---
name: quinotospec-syntax-validate
description: Validates proposals, user stories, tasks and changelog using the common contract, with legacy compatibility.
---

# Skill: Quinotospec Syntax Validate

Uses the common contract before applying, archiving, distributing or importing artifacts.

## Canonical command

```bash
python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
```

To inspect the normalized model:

```bash
python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json
```

## What it validates

- Proposal: ID, prefix, date, state, priority, complexity and services.
- User stories: canonical table, `US-MNEM-suffix-NNN` IDs, criteria, priority, estimate and service.
- Tasks: canonical 11-column table, `TSK-MNEM-suffix-NNN` IDs, explicit relation to a story, dependencies and `[ ]`/`[x]` state.
- Changelog: v2 preferred, v1 accepted, frontmatter/heading, summary and `Tiempo Ahorrado`/`Time Saved`.
- Constitution: if it exists, resolved placeholders, explicit state and verifiable principles.
- Integrity: duplicate IDs, unregistered prefixes, orphan stories and tasks without story.

## Compatibility

The parser accepts old tables, `## US-...`/`## TSK-...` blocks, `**Estado**: completada`, short IDs and `all_tasks.md` as a derived index. Legacy formats generate warnings; they are not rewritten automatically.

## Usage by type

```bash
/quinotospec-syntax-validate --type proposal --slug {{SLUG}}
/quinotospec-syntax-validate --type user-stories --slug {{SLUG}}
/quinotospec-syntax-validate --type tasks --slug {{SLUG}}
/quinotospec-syntax-validate --type changelog
/quinotospec-syntax-validate --type all --strict
```

## Flags

- `--type`: limits the review to `proposal`, `user-stories`, `tasks`, `changelog` or `all`.
- `--slug`: selects a specific proposal.
- `--strict`: also fails on warnings.
- `--json`: stable output for CI.
- `--fix`: only allows safe structural corrections; does not migrate legacy automatically.

## Integration

This skill is a precondition for:

- `@quinotospec.apply`
- `@quinotospec.archive`
- `@quinotospec.distribute`
- `@quinotospec.create-tasks`

An error blocks the workflow. A warning requires explicit confirmation in strict mode.

## Output

```json
{
  "valid": true,
  "blocking": false,
  "errors": [],
  "warnings": []
}
```
