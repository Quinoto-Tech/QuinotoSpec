---
name: quinotospec-create-prd
description: Create a Product Requirements Document (PRD) to validate product ideas before committing development resources
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.create-prd` command delegates here by file.

# Skill: Create Prd

This workflow guides you through creating a structured Product Requirements Document (PRD) to validate product ideas before committing development resources. The PRD is a living document that evolves during the work session.

## Output language

All PRD content (sections, descriptions, user personas, metrics, tables) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

**Required inputs:**
- `PRD_TOPIC`: The topic, problem or product opportunity to document.
- `PRD_AUDIENCE`: Main product audience (e.g. "B2B developers", "end users", "internal teams").

**Workflow:**

1. **Contextualization**
   - Review `.quinoto-spec/discovery/` to understand the project context
   - Especially `08-product-and-agreements.md` for product vision and existing agreements
   - If no discovery exists, run `/quinotospec.discovery` first

2. **Topic Exploration**
   - Investigate what currently exists related to `{{PRD_TOPIC}}`
   - Identify current user pain points
   - Search for related features or documents in `.quinoto-spec/proposals/`

3. **PRD Generation**
   - Create directory `.quinoto-spec/prd/{{SLUG}}/`
   - Generate `prd.md` with the following structure:

## PRD.md Structure

```markdown
---
prd_id: {{PRD_ID}}
topic: {{PRD_TOPIC}}
audience: {{PRD_AUDIENCE}}
created_date: {{DATE}}
status: 🟡 Draft
version: 0.1
---

# Product Requirements Document: {{PRD_NAME}}

## 1. Executive Summary
- Problem/Opportunity identified
- Concise value proposition
- Expected impact (quantified if possible)

## 2. User Personas
| Persona | Description | Needs | Pain Points |
|---------|-------------|-------|-------------|
|         |             |       |             |

## 3. Problem Statement
- **Problem Statement**: Clear description of the problem
- **Context**: When, where, how it occurs
- **Impact**: Quantification of pain (time, money, conversion)

## 4. Goals & Objectives
| Objective | Metric | Target | Timeline |
|-----------|--------|--------|----------|
|           |        |        |          |

## 5. Feature Requirements

### 5.1 Core Features
| Feature | Description | Priority | Estimation |
|---------|-------------|----------|------------|
|         |             | P0/P1/P2  |            |

### 5.2 Secondary Features
| Feature | Description | Priority | Estimation |
|---------|-------------|----------|------------|
|         |             | P0/P1/P2  |            |

### 5.3 Out of Scope
- List of explicitly excluded features

## 6. User Stories

### Must Have
- **AS** [persona]
- **I WANT** [functionality]
- **SO THAT** [benefit]
- **ACCEPTANCE CRITERIA**:
  - [ ] Given... When... Then...

### Should Have
- ...

## 7. User Flows
- Mermaid flow diagrams showing main flows
- Happy path and edge cases

## 8. Technical Considerations
- Identified technical constraints
- Required integrations
- External dependencies
- Compliance/security considerations

## 9. Metrics & Success Criteria
| KPI | Baseline | Target | Measurement |
|-----|----------|--------|-------------|
|     |          |        |             |

## 10. Risks & Open Questions
| Risk/Question | Impact | Status |
|---------------|--------|--------|
|               |        | 🔴 Open |

## 11. Competitive Analysis (optional)
- Competing products
- Proposed differentiators

## 12. Appendices
- Research links
- Meeting notes
- Feedback collected

---

## 13. Validation Checklist
- [ ] At least 3 user personas defined
- [ ] At least 5 user stories (2 Must Have, 2 Should Have, 1 Could Have)
- [ ] KPIs with baseline and target
- [ ] User flow diagrammed
- [ ] Internal review completed
```

4. **Iteration and Refinement**
   - Present the draft to the user
   - Collect feedback and adjust
   - Update version to 0.2, 0.3, etc.

5. **Mark Done**
   - When the PRD is validated, change status to 🟢 Validated
   - Use skill `quinotospec-mark-done` if applicable

**Prefix Management:**
- Register the PRD in `.quinoto-spec/prefix-registry.md` with prefix `PRD-{code}` (e.g. `PRD-0001`)

**Note:** Unlike a Technical Proposal, the PRD focuses on the "what" and "why", not the "how". Technical implementation comes later via `/quinotospec.create-proposal`.

**MANDATORY Final Instruction (Changelog):**
Once the PRD is completed, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: PRD Generated: {{PRD_NAME}}
- **Summary**: Generated the Product Requirements Document '{{PRD_NAME}}' in `.quinoto-spec/prd/{{SLUG}}/prd.md`. Audience: {{PRD_AUDIENCE}}.
