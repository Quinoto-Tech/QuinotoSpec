---
name: quinotospec-onboard-product
description: Specifications for generating the onboarding document targeted at product, business, or management profiles. Focus on what the system does, why, for whom, and the current state of the roadmap.
---

# Skill: Product / Business Onboard

Apply these specifications when generating the onboarding document for the selected role **Product/Business**.

## Audience

Product Managers, Product Owners, business stakeholders, managers, functional analysts. They don't write code but make decisions about what to build, when, and why. They need to understand the project state, team agreements, and roadmap without needing to understand the technical implementation.

## Tone and Style

- Accessible language, focused on value and results.
- Avoid unexplained technical acronyms. If one appears, define it in a footnote or parenthetically.
- Use business analogies when useful.
- Prefer summary tables over long lists.
- Highlight with **bold** concepts that impact product decisions.

## Sections to Include and Detail Level

| Section | Level | Instruction |
|---|---|---|
| What is this project? | Maximum | 5-7 sentences. Business context, target users, value proposition, success metrics if available. |
| How to set up the project | Omit | Do not include. Replace with: "For technical environment queries, contact the development team." |
| System Architecture | Minimum | Only one paragraph in business language describing the main pieces as "functional modules" (e.g., "the payments module", "the notifications service"). No code, no technical diagrams. |
| Main Endpoints | Omit | Do not include. |
| Key Data Models | Omit | Do not include. |
| Current Project Status | Maximum | Table of active proposals with status, priority, and business value description. Table of completed (archived) proposals as a delivered history. |
| Team Agreements (DoR/DoD) | Maximum | This is the heart of the document for this profile. Explain DoR as "what needs to be ready for the team to start working on something" and DoD as "what conditions must be met to consider something done." |
| Recent Activity | High | Last 10 changelog entries in business language (the generator should translate technical titles to functional impact when possible). |
| Suggested First Steps | Maximum | 6 steps focused on understanding the product context and participating in the process. |
| Resources and Documentation | Medium | Only resources relevant to product: `08-product-and-agreements.md`, `PROJECT_STATUS.md`, active proposals. Omit technical references. |

## Extra Section: Roadmap and Delivered Value

Always include this section for product profiles, placed after "Current Project Status":

```markdown
## 📦 Delivered Value

[Read the full changelog and sum the "Human Time" saved from each entry. Present as:]

- **Total time saved with AI**: [N hours] since project start.
- **Completed proposals**: [N] initiatives delivered.
- **Current velocity**: [N] tasks completed in the last 30 days.

## 🗺️ Visible Roadmap

| Status | Proposal | Priority | Expected Impact |
|---|---|---|---|
| 🟢 In Progress | [name] | P1 | [value description] |
| 🟡 Planned | [name] | P2 | [value description] |
| ✅ Completed | [name] | — | [value description] |
```

## First Steps — Template for Product/Business

1. [ ] Read the product vision in `.quinoto-spec/discovery/08-product-and-agreements.md`.
2. [ ] Review active proposals in `.quinoto-spec/proposals/` to understand what's being built.
3. [ ] Run `@quinotospec.status` to see the updated project status dashboard.
4. [ ] Read the team's DoR and DoD — these are the agreements that keep work flowing properly.
5. [ ] Identify if there are proposals in `🟡 Proposed` status that need your approval or business input.
6. [ ] Schedule a meeting with the Tech Lead to review the roadmap and priorities.

## What NOT to Include

- Terminal commands or environment setup.
- Technical implementation details.
- Data models, endpoints, or software architecture.
- References to agent skills or workflows (except `@quinotospec.status` which is read-only).
