---
name: quinotospec-specs-init
description: Initialize the specs/ directory from discovery or existing proposals
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.specs-init` command delegates here by file.

# Skill: Specs Init

Initialize the `specs/` directory with requirements extracted from discovery or active proposals. Useful for projects that already used QuinotoSpec before delta-specs, or to create the initial specs base from scratch.

## Modes

| Mode | Flag | Source |
|------|------|--------|
| **From Discovery** | `--from-discovery` | `.quinoto-spec/discovery/` (03-architecture, 05-data-and-services, 04-endpoints) |
| **From Proposals** | `--from-proposals` | Active `.quinoto-spec/proposals/*/proposal.md` |
| **From Scratch** | (default) | `01-stack-profile.md` for domain structure |

---

## Step 1 — Verify State

1. Check if `.quinoto-spec/specs/` already has `.md` files (not just README.md).
2. If it has files:
   - Show: `specs/ already contains {{N}} files across {{M}} domains.`
   - Warn that the operation may overwrite existing content.
   - Ask for confirmation. If the user does not confirm, stop.
3. If no files exist (only README.md or empty), continue.

---

## Step 2 — Identify Domains

Based on the selected mode:

### `--from-discovery` Mode
1. Read `.quinoto-spec/discovery/03-architecture.md`:
   - Extract names of services/sub-projects mentioned.
   - Look for patterns: `**Service:**`/`**Servicio:**`, `**Component:**`/`**Componente:**`, `- service:`/`- servicio:`, Mermaid diagrams.
2. Read `.quinoto-spec/discovery/05-data-and-services.md`:
   - Extract entities and external services.
   - Group entities by domain.
3. Read `.quinoto-spec/discovery/04-endpoints-and-openapi.md`:
   - Extract endpoints and group by prefix/domain (e.g. `/auth/*` → auth, `/api/users/*` → users).
4. Consolidate list of unique domains.

### `--from-proposals` Mode
1. Read all active proposals in `.quinoto-spec/proposals/*/proposal.md`.
2. Extract `**Affected Services:**` (or `**Servicios Afectados:**`) from each proposal.
3. Consolidate list of unique domains.
4. For each domain, extract requirements from the `Detailed Technical Specification` section (or `Especificación Técnica Detallada`):
   - Parse code blocks, endpoint descriptions, business rules.
   - Convert to `### Requirement: {{name}}` format.
   - If there is enough information, add GIVEN/WHEN/THEN scenarios.

### Default Mode (From Scratch)
1. Read `.quinoto-spec/discovery/01-stack-profile.md` if it exists.
2. If no discovery exists, ask the user to list the project's domains/services.
3. Create empty directory structure with `specs/<domain>/spec.md` for each domain.

---

## Step 3 — Generate Specs per Domain

For each identified domain:

1. Create directory `.quinoto-spec/specs/{{domain}}/` if it doesn't exist.
2. Create `.quinoto-spec/specs/{{domain}}/spec.md` with the following format:

```markdown
# Spec: {{domain}}

> **Initialized:** {{DATE}}
> **Source:** {{discovery | proposals | manual}}

---

## Current Requirements

<!--
  Current system requirements for the {{domain}} domain.

  Format:
  ### Requirement: Name
  The system SHALL/MUST/SHOULD ...

  #### Scenario: Name (optional)
  - GIVEN precondition
  - WHEN action
  - THEN expected outcome

  This file is updated automatically when archiving proposals with delta-specs/.
  DO NOT edit manually — changes are made via proposals.
-->
```

3. If the mode is `--from-proposals` or `--from-discovery`, populate `Current Requirements` with the extracted requirements.

---

## Step 4 — Generate Specs README

Create or update `.quinoto-spec/specs/README.md`:

```markdown
# Specs — Source of Truth

This directory contains the canonical system specification, organized by domain/service.

## Domains

{{LIST_OF_DOMAINS_AND_DESCRIPTIONS}}

## Format

Each `spec.md` contains requirements in the format:

### Requirement: Name
The system SHALL...

#### Scenario: Name (optional)
- GIVEN precondition
- WHEN action
- THEN expected outcome

## Updates

Specs are updated automatically when archiving proposals that contain `delta-specs/`.
The merge engine applies ADDED (append), MODIFIED (replace), REMOVED (delete), RENAMED (rename).

## Link to Discovery

Specs reflect the current state of the system.
To understand the stack, architecture and context, see `.quinoto-spec/discovery/`.
```

---

## Step 5 — Final Report

Show summary:

```
✓ specs/ initialized

  Mode: {{MODE}}
  Domains: {{N}}
  Requirements generated: {{TOTAL}}

  Domains created:
  {{LIST_OF_DOMAINS_WITH_COUNT}}

  Next steps:
    1. @quinotospec.create-proposal → Proposals will now generate delta-specs/
    2. @quinotospec.archive → When archiving, delta-specs are merged into specs/
```

---

## Step 6 — Changelog (MANDATORY)

Execute skill `quinotospec-update-changelog`:
- **Action Title**: Specs Initialized
- **Summary**: Initialized specs/ with {{N}} domains and {{TOTAL}} requirements from {{MODE}}.

---

## Flags

| Flag | Description |
|------|-------------|
| `--from-discovery` | Extract domains and requirements from `.quinoto-spec/discovery/` |
| `--from-proposals` | Extract requirements from active proposals |
| `--force` | Overwrite existing specs without confirmation |

---

## Examples

```
# Initialize from discovery
@quinotospec.specs-init --from-discovery

# Migrate old proposals to specs
@quinotospec.specs-init --from-proposals

# Create empty structure
@quinotospec.specs-init

# Force regeneration
@quinotospec.specs-init --from-discovery --force
```
