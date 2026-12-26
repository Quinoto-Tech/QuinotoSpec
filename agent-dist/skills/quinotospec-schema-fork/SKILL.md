---
name: quinotospec-schema-fork
description: Creates a customized copy of the artifact schema to adapt it to the project's workflow
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.schema-fork` command delegates here by file.

# Skill: Schema Fork

Allows creating a customized version of the artifact schema (`schema.yaml`) adapted to the project's specific workflow. Useful when the default schema doesn't fit the team's process.

## Modes

| Flag | Description |
|------|-------------|
| `--from <schema>` | Base schema to fork from (default: `quinotospec-default`) |
| `--name <name>` | Name for the new schema |
| `--add-artifact <id>` | Adds a new artifact (asks interactively) |
| `--remove-artifact <id>` | Removes an artifact from the schema |
| `--skip-optional` | Omits artifacts marked as optional |
| `--preview` | Shows the resulting schema without writing it |

---

## Step 1 — Load Base Schema

1. Determine source schema:
   - If `--from`: look for `.quinoto-spec/schema.yaml` (if it exists) or `agent-dist/templates/schema-template.yaml`
   - Default: `agent-dist/templates/schema-template.yaml`
2. Parse YAML and show summary:
   ```
   Schema: quinotospec-default (v1)
   Artifacts: 7
   Phases: 4
   Validation rules: 3
   ```

---

## Step 2 — Customize

### If using `--add-artifact`:

Ask interactively (one question at a time):

1. **Artifact ID:** Unique identifier (e.g., `security-review`)
2. **Generated glob:** Relative path to `.quinoto-spec/` (e.g., `proposals/{slug}/security-review.md`)
3. **Dependencies:** List of artifact IDs that must exist before (comma-separated)
4. **Template:** Path to template (optional, e.g., `security-review-template.md`)
5. **Instruction:** Mini-prompt the agent receives
6. **Optional:** Whether this artifact is optional (doesn't block dependents)
7. **Phase:** Which cycle phase it belongs to (setup/planning/breakdown/implementation)

### If using `--remove-artifact`:

1. Verify the artifact exists in the schema.
2. Warn: `⚠️ Removing '{id}' may break dependencies. Affected artifacts: {list}.`
3. If confirmed, remove the artifact and update `requires` of artifacts that depended on it.
4. If the removed artifact was required by `apply.requires`, warn and ask for an alternative.

### If using `--skip-optional`:

Remove all artifacts with `optional: true` from the schema. Useful for teams wanting a minimal flow.

---

## Step 3 — Validate Resulting Schema

Before writing:

1. Verify there are no circular dependencies.
2. Verify all `requires` reference existing artifacts.
3. Verify `apply.requires` references existing artifacts.
4. Verify `phases` references existing artifacts.

If there are errors, show them and ask whether to correct or abort.

---

## Step 4 — Write Schema

1. If `--preview`, show the complete YAML and stop.
2. If `.quinoto-spec/schema.yaml` already exists:
   - Warn that it will be overwritten.
   - Backup to `.quinoto-spec/schema.yaml.bak`.
3. Write `.quinoto-spec/schema.yaml` with:
   - `name:` updated
   - `version:` incremented
   - `description:` updated with date and fork reason
   - Metadata: `forked_from: quinotospec-default`, `forked_date: {{DATE}}`

---

## Step 5 — Final Report

```
✓ Schema forked: mi-custom-flow (v1)

  Artifacts: 6 (-1 removed, +0 added)
  Phases: 3
  Changes:
    - Removed: security-review
    - Modified: user-stories now requires [delta-specs, design]

  Schema saved at: .quinoto-spec/schema.yaml
  Backup: .quinoto-spec/schema.yaml.bak

  To use: the artifact engine automatically detects the local schema.
  To restore: rm .quinoto-spec/schema.yaml && mv .quinoto-spec/schema.yaml.bak .quinoto-spec/schema.yaml
```

---

## Step 6 — Changelog (MANDATORY)

Run the `quinotospec-update-changelog` skill:
- **Action Title**: Schema Forked: {{SCHEMA_NAME}}
- **Summary**: Created custom schema '{{SCHEMA_NAME}}' from {{SOURCE}}. {{N}} artifacts, {{CHANGES}}.

---

## Examples

```
# Fork the default schema
@quinotospec.schema-fork --name my-flow

# Add a new artifact
@quinotospec.schema-fork --add-artifact security-review

# Remove optional artifacts
@quinotospec.schema-fork --skip-optional --name minimal-flow

# Preview without saving
@quinotospec.schema-fork --remove-artifact design --preview

# Combine operations
@quinotospec.schema-fork --name enterprise --add-artifact compliance-check --skip-optional
```
