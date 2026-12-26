---
name: Constitution Template
description: Template to generate .quinoto-spec/constitution.md with verifiable project principles
---

# Project Constitution — {{PROJECT_NAME}}

> **Version:** 1.0.0
> **Date:** {{DATE}}
> **Stack:** {{STACK}}
> **Owner:** {{OWNER}}
> **Status:** draft — requires explicit approval

This constitution defines architecture and implementation decisions. It does not override global, legal, security rules, or the TDD and verify-before-done gates; it can only add stricter constraints. All workflows must review its principles.

---

## Fundamental Principles

### I. Code Quality

- **CODE-01:** {{PRINCIPLE_QUALITY}}
- **CODE-02:** {{PRINCIPLE_SIMPLICITY}}

### II. Testing Standards

- **TEST-01:** {{PRINCIPLE_TESTING}}
- **TEST-02:** {{COVERAGE_OR_NA}}

### III. UX Consistency

- **UX-01:** {{PRINCIPLE_UX_OR_NA}}
- **UX-02:** {{ACCESSIBILITY_OR_NA}}

### IV. Performance Requirements

- **PERF-01:** {{PERFORMANCE_OR_NA}}
- **PERF-02:** {{PERFORMANCE_BUDGET_OR_NA}}

---

## Additional Constraints

### Security

- **SEC-01:** {{SECURITY_REQUIREMENT}}

### Regulatory Compliance

- **COMP-01:** {{COMPLIANCE_OR_NA}}

### Dependencies and Stack

- **DEP-01:** {{DEPENDENCY_RULE}}

---

## Development Flow

### Review Process

- Every PR must verify compliance with this constitution.
- The checklist includes quality, testing, security, performance, and applicable principles.
- Each exception records the reason, owner, and review date.

### Quality Gates

- [ ] **Simplicity Gate:** Can it be made simpler without losing value?
- [ ] **Anti-Abstraction Gate:** Is the abstraction justified by real usage?
- [ ] **Integration-First Gate:** Was integration tested before using deep mocks?
- [ ] **Constitution Gate:** Does the implementation comply with all active principles?

---

## Governance

- Amendments require a proposal, review, and explicit approval.
- Speculative capabilities are not added.
- Breaking changes require a major version bump.
- A global rule always takes precedence over a local exception.

## Approval

- [ ] Principles reviewed by the user
- [ ] Placeholders resolved or marked `N/A — not applicable`
- [ ] Status explicitly approved
- [ ] Approval record validated in `.quinoto-spec/approvals/{{APPROVAL_ID}}.json`
