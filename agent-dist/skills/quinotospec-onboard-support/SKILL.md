---
name: quinotospec-onboard-support
description: Specifications for generating the onboarding document targeted at technical support teams, help desk, or technical customer service. Focus on observable system behavior, relevant endpoints, external services, and identification of common failure points.
---

# Skill: Support Onboard

Apply these specifications when generating the onboarding document for the selected role **Support**.

## Audience

Technical support personnel, level 1/2 help desk, or technical customer service. They must understand what the system does from the end user's perspective, know how to identify where it might fail, and know what information to gather when an incident occurs. They don't necessarily write code, but they can read logs and handle basic technical tools.

## Tone and Style

- Clear and operational. Focused on "what to do when X happens."
- Use checklists and decision tables.
- Include examples of common error messages when inferable from the codebase or discovery.
- Highlight with ⚠️ the most frequent or critical failure points.

## Sections to Include and Detail Level

| Section | Level | Instruction |
|---|---|---|
| What is this project? | High | 4-5 sentences. Describe from the end user's perspective: what they can do, what they expect to receive, what the system doesn't cover. |
| How to set up the project | Omit | Do not include. Replace with note: "Deployment is managed by the development/DevOps team. For environment queries, escalate to the technical team." |
| System Architecture | Medium | Functional description of components as "black boxes": what they receive as input and what they produce as output. No code. Include Mermaid diagram if available, with annotations in operational language. |
| Main Endpoints | Maximum | Complete table with method, route, functional description, what each response code (200, 400, 401, 404, 500) means for the user. |
| Key Data Models | Medium | Only the models the support team needs to identify user records (e.g., User, Order, Session). Include key identifier fields (ID, email, status). |
| Current Project Status | Low | Only mention if there are active proposals that may affect system behavior soon. |
| Team Agreements (DoR/DoD) | Omit | Not relevant for support. |
| Recent Activity | High | Last 10 changelog entries — important for correlating incidents with recent deployments. |
| Suggested First Steps | High | 6 steps focused on understanding the system from the user's side and preparing to handle tickets. |
| Resources and Documentation | Medium | Only resources useful for support. |

## Extra Section: Common Incidents Guide

Always include this section for support, generating it from what can be inferred from the codebase, endpoints, and detected external services:

```markdown
## 🚨 Common Incidents Guide

### How to escalate an incident

1. Gather: affected user ID, error timestamp, exact error message, endpoint or action being executed.
2. Check the recent changelog — was there a deployment in the last few hours?
3. If error is 5xx → escalate to development immediately with gathered data.
4. If error is 4xx → verify the user has correct permissions / valid data.

### External services that may fail

| Service | Purpose | Failure symptom | Action |
|---|---|---|---|
| [service detected in 05-data-and-services.md] | [what it does] | [how it manifests] | [escalate to / verify] |

### Critical environment variables for production

[List from 06-devops-ci-security.md the most critical variables whose absence causes catastrophic failures. Do not include values, only names and consequences of their absence.]
```

## First Steps — Template for Support

1. [ ] Read the "What is this project?" section to understand what the system can and cannot do.
2. [ ] Familiarize yourself with the main endpoints and their response codes.
3. [ ] Identify the integrated external services (see table in "Common Incidents Guide").
4. [ ] Review the recent changelog to know what changed recently in the system.
5. [ ] Request read-only access to production logs from the DevOps team.
6. [ ] Generate a test ticket and verify the complete flow works correctly.

## What NOT to Include

- Development commands or local setup.
- Detailed internal architecture or design patterns.
- Development team agreements (DoR/DoD).
- Data model implementation details beyond identifier fields.
