---
name: quinotospec-validate
description: Runs validation checks on QuinotoSpec state and artifact contract before critical workflows.
---

# Skill: QuinotoSpec Validate

Use this skill as a precondition before creating or modifying artifacts.

## Preflight

```bash
python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
```

This command validates the common contract for proposals, stories, tasks, IDs, states, and changelog. It must run before `create-proposal`, `create-user-stories`, `create-tasks`, `apply`, and `archive`.

## Project Checks

1. `.quinoto-spec/discovery/` exists and contains the eight expected files.
2. `08-product-and-agreements.md` has real DoR/DoD content.
3. `.quinoto-spec/prefix-registry.md` exists and does not contain duplicate prefixes.
4. At least one changelog source exists: `.quinoto-spec/changelog/` (v2) or `.quinoto-spec/quinoto-spec-changelog.md` (v1 legacy). v2 is the canonical format.
5. Active proposals have a proposal.md, registered prefix, date, and valid state.
6. Each task has an explicit relationship with an existing story.
7. Files in `_archived/` are not modified during a normal workflow.
8. Discovery does not exceed 30 days without an alert.
9. If `.quinoto-spec/constitution.md` exists, validate that it has no unresolved placeholders and register whether it is `draft` or `active`; if active, its gates are mandatory.

## Behavior

- Contract errors or mandatory check failures: stop the workflow.
- Warnings: inform and request confirmation in strict mode.
- Changelog: always use `quinotospec-update-changelog`; never delete v2 entries.
- Archived artifacts: read-only; any restoration requires explicit approval.
- Human decisions: when the gate is applicable, validate the structured record with `rules_enforce.py --require-approval`; does not accept `--approved-critical` as a substitute.

## Flags

- `--quick`: discovery, prefixes, and basic contract.
- `--full`: all project and contract checks.
- `--strict`: turns warnings into blockers.
- `--json`: stable output for CI.
- `--fix`: only corrects safe structure; never rewrites legacy content without confirmation.

## Output

```json
{
  "valid": true,
  "blocking": false,
  "errors": [],
  "warnings": [],
  "contract_version": 1
}
```

## Checksums

In full mode, checksums are optional and must be generated with a documented secure algorithm. A missing checksum is not considered sufficient evidence; report the status and proceed only with confirmation when the project policy allows it.
