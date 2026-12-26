---
name: quinotospec-onboard-general
description: Specifications for generating the onboarding document in General mode. Mixed audience, balanced coverage of all project areas.
---

# Skill: Onboard General

Apply these specifications when generating the onboarding document and the selected ROLE is **General**.

## Audience

Anyone who needs a complete view of the project without a specific technical or business focus. They may be a new member who does not yet have a defined role, an external stakeholder, or someone reviewing the project for the first time.

## Tone and Style

- Clear and professional language, without excessive jargon.
- When using a technical term, define it briefly the first time it appears.
- Short sentences. Paragraphs of at most 4 lines.
- Use lists and tables whenever possible instead of continuous text.

## Sections to Include and Detail Level

| Section | Level | Instruction |
|---------|-------|-------------|
| What is this project? | High | 4-6 sentences. Include who it is for and what problem it solves. |
| How to run the project | Medium | Basic commands, prerequisites, and environment variables. Do not go into advanced flags. |
| System Architecture | Medium | Layer description in 2-3 paragraphs + component table. Include Mermaid diagram if it exists. Omit internal implementation details. |
| Main Endpoints | Low | Maximum 8 endpoints. Only path, method, and one-line description. Omit detailed payloads. |
| Key Data Models | Low | Maximum 3 models, only the most important fields. |
| Current Project State | High | Complete table of active proposals with status, priority, and progress. |
| Team Agreements (DoR/DoD) | Medium | Include in full if it exists. If not, just a warning. |
| Recent Activity | Medium | Last 7 changelog entries. |
| Suggested First Steps | High | 6 balanced steps: 2 technical, 2 business context, 2 team process. |
| Resources and Documentation | High | Include complete table. |

## First Steps — Template for General Role

Generate this list adapted to the real project context:

1. [ ] Run the project locally and run the tests.
2. [ ] Read the `README.md` and the product vision in `08-product-and-agreements.md`.
3. [ ] Review the project dashboard with `@quinotospec.status`.
4. [ ] Read the highest-priority active proposal in `.quinoto-spec/proposals/`.
5. [ ] Learn the team agreements (DoR/DoD).
6. [ ] Identify who to consult per area by reviewing the `Affected Services` of each proposal.

## What NOT to include

- Endpoint implementation details (payloads, full schemas).
- Migration scripts or seeds.
- Advanced CI/CD configuration.
- Security vulnerability details.
