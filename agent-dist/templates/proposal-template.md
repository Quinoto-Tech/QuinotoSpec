---
name: Proposal Template
description: Template to generate proposal.md with executive summary, delta-specs, and implementation plan
---

# Technical Proposal: {{PROPOSAL_NAME}}

**Contract Version:** 1
**ID:** {{DATE_PREFIX}}-{{SLUG}}
**Prefix:** {{PREFIX}}
**Creation Date:** {{DATE}}
**Status:** 🟡 Proposed
**Priority:** P1
**Complexity:** Medium
**Affected Services:** {{SERVICES}}
**Author:** {{AUTHOR}}

---

## Executive Summary

{{SUMMARY — problem, proposed solution, expected impact, 3-5 lines}}

---

## Context and Problem

### Current Problem
{{description of the problem motivating the proposal}}

### Evidence / Discovery
- Relevant stack: {{reference to 01-stack-profile.md}}
- Affected architecture: {{reference to 03-architecture.md}}
- Endpoints/services: {{reference to 04-endpoints-and-openapi.md}}
- Debt/findings: {{reference to 07-findings-and-recommendations.md}}

---

## Proposed Solution

### Approach
{{high-level technical approach}}

### Alternatives Considered
| Alternative | Pros | Cons | Discarded because |
|-------------|------|------|-------------------|
| {{alt 1}} | {{pros}} | {{cons}} | {{reason}} |

### Delta Specs
Detailed requirements are in `delta-specs/`:
- `delta-specs/{{DOMAIN}}/spec.md` — ADDED / MODIFIED / REMOVED / RENAMED sections with optional GIVEN/WHEN/THEN scenarios

---

## Scope

### Includes
- {{item 1}}
- {{item 2}}

### Does Not Include (Out of Scope)
- {{item}}

### Affected Services/Domains
- {{service/domain 1}}
- {{service/domain 2}}

---

## Risks and Mitigations

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| {{risk}} | {{high/medium/low}} | {{high/medium/low}} | {{action}} |

---

## Implementation Plan

1. **User Stories** → `user-stories.md` (breakdown by value)
2. **Tasks** → `*_tasks.md` (atomic, verifiable)
3. **Apply** → incremental implementation with tests
4. **Changelog** → traceability via `quinotospec-update-changelog`
5. **Archive** → merge delta-specs into `specs/`

### Success Criteria
- [ ] {{criterion 1}}
- [ ] {{criterion 2}}

---

## Verification Plan

- Tests: {{command per stack, e.g. npm test / pytest / cargo test}}
- Validation: `/quinotospec-syntax-validate --type proposal --slug {{SLUG}}`
- Review: `/quinotospec.review` against acceptance criteria

---

## References

- Discovery: `.quinoto-spec/discovery/`
- Schema: `.quinoto-spec/schema.yaml`
- Rules: `agent-dist/rules/quinotospec-rules.md`
