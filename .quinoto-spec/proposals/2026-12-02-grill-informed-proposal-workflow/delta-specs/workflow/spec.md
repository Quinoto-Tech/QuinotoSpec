---
name: Delta Spec — workflow
description: Requisitos incrementales para alineación de decisiones en proposal y party mode
---

# Delta Spec: workflow — grill-informed-proposal-workflow

**Contract Version:** 1
**Proposal ID:** 2026-12-02-grill-informed-proposal-workflow
**Propuesta:** Grill-Informed Proposal Workflow
**Prefijo:** GRIL-c9f2
**Fecha de Creación:** 2026-12-02
**Estado:** proposed

---

## ADDED Requirements

### Requirement: Decision Alignment before Proposal Artifacts
Create Proposal SHALL inspect available project facts before asking the user, ask one consequential design decision at a time with a reasoned recommendation, update dependent questions after each answer, and wait for explicit user confirmation of the decision ledger before writing proposal artifacts.

#### Scenario: Repository contains the answer
- **GIVEN** a question can be resolved from Discovery, specs, active proposals, or source files
- **WHEN** Create Proposal prepares its decision interview
- **THEN** the agent SHALL inspect and cite that source instead of asking the user to repeat the fact

#### Scenario: Proposal decisions are aligned
- **GIVEN** one or more consequential decisions remain unresolved
- **WHEN** the user answers each decision and the agent presents the final ledger
- **THEN** the agent SHALL write no proposal artifact until the user explicitly confirms the shared understanding

### Requirement: Party Mode Decision Handoff
Party Mode SHALL preserve agent disagreement, distinguish facts from user decisions and assumptions, and adaptively ask the user one decision at a time only when consequential decisions remain open; `--no-grill` MAY skip this interview, but `--yes` SHALL NOT bypass human decisions or final confirmation.

#### Scenario: Party Mode feeds Create Proposal
- **GIVEN** Party Mode was invoked by Create Proposal and the user confirmed its decision ledger
- **WHEN** Create Proposal continues
- **THEN** it SHALL reuse confirmed decisions and SHALL NOT ask them again unless new contradictory evidence appears

---

## MODIFIED Requirements

<!-- Sin cambios a requisitos existentes. -->

---

## REMOVED Requirements

<!-- Sin cambios a requisitos existentes. -->

---

## RENAMED Requirements

<!-- Sin cambios a requisitos existentes. -->
