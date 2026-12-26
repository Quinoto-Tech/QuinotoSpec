---
name: Delta Spec Template
description: Template to generate delta-spec files with ADDED/MODIFIED/REMOVED/RENAMED sections
---

# Delta Spec: {{DOMAIN}} — {{PROPOSAL_SLUG}}

**Contract Version:** 1
**Proposal ID:** {{PROPOSAL_ID}}
**Proposal:** {{PROPOSAL_NAME}}
**Prefix:** {{PREFIX}}
**Creation Date:** {{DATE}}
**Status:** proposed

---

## ADDED Requirements

<!--
  New requirements that this proposal introduces.
  Use SHALL/MUST for normative requirements, SHOULD for recommendations.
  GIVEN/WHEN/THEN is optional.
-->

### Requirement: {{REQUIREMENT_NAME}}
The system SHALL {{requirement}}.

#### Scenario: {{scenario_name}} (optional)
- **GIVEN** {{precondition}}
- **WHEN** {{action}}
- **THEN** {{expected_outcome}}

---

## MODIFIED Requirements

<!--
  Existing requirements that change.
  Always include Was: (previous text) and Reason: (reason for change).
  If specs/ does not exist yet, this section remains empty.
-->

### Requirement: {{REQUIREMENT_NAME}}
{{new_requirement_text}}

**Was:** {{old_requirement_text}}
**Reason:** {{why_this_changed}}

---

## REMOVED Requirements

<!--
  Requirements that are being removed.
  Always include Reason: (reason) and Migration: (how to handle the removal).
-->

### Requirement: {{REQUIREMENT_NAME}}
**Reason:** {{why_removed}}
**Migration:** {{how_to_handle — affected endpoints, data, configs, users}}

---

## RENAMED Requirements

<!--
  Requirements whose name changes (content may also change via MODIFIED).
-->

### Requirement: {{OLD_NAME}} → {{NEW_NAME}}
**Reason:** {{why_renamed}}

---

## Usage Notes

### Requirement Format
- `SHALL` / `MUST`: mandatory, normative
- `SHOULD`: strong recommendation
- `MAY`: optional, at discretion

### GIVEN/WHEN/THEN Scenarios
- Optional. If the user does not request them, do not force them.
- If included, each `### Requirement:` can have 1+ scenarios.
- A scenario tests ONE behavior only.

### Block Rules
- Each `### Requirement: {{name}}` is an atomic block.
- The merge engine operates at the block level (searches by exact name).
- MODIFIED replaces the entire block.
- REMOVED deletes the entire block.

### No Changes in a Domain
- If a domain has no changes, do not create a spec file for that domain.
- Only create `delta-specs/<domain>/spec.md` if there is at least one ADDED, MODIFIED, REMOVED, or RENAMED.
