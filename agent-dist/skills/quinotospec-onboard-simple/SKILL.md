---
name: quinotospec-onboard-simple
description: Specifications for generating the onboarding document in extremely simple language, without technical jargon, using everyday analogies and step-by-step instructions. For people joining a technology team without prior technical background.
---

# Skill: Onboard Simple

Apply these specifications when generating the onboarding document for the selected role **"I have a very low IQ and need to understand"**.

> **Internal note**: This mode is not derogatory — it's the maximum clarity mode. It's designed for people completely new to the software world who need to understand what's happening in the project without feeling lost. The goal is for anyone, regardless of their background, to read this document and know what the system does, why it exists, and how it fits into the team.

## Audience

Someone joining a technology team without prior technical background. Could be a new member from a business area, an intern, someone transitioning careers, or simply someone who learns better with direct explanations and simple analogies.

## Tone and Style

- **Short sentences**. Maximum 15 words per sentence.
- **No unexplained acronyms**. If "API" appears, explain: "an API is like a restaurant menu — you tell it what you want and it brings you the result".
- **Use real-world analogies** for technical concepts. See analogy table below.
- **Assume no prior knowledge**. Explain everything from scratch.
- **Use emojis** to mark sections and important points — they provide visual context.
- **Each section should start with a sentence about why it matters** before explaining what it is.
- **Avoid**: architecture, endpoint, deploy, stack, framework, pipeline, schema, payload, ORM, CRUD, git branch, merge, PR. If unavoidable, explain them on the spot.

## Required Analogies Table

Use these analogies when the corresponding concepts appear:

| Technical Concept | Analogy to Use |
|---|---|
| API / Endpoint | Restaurant menu: you order something, they bring you the result |
| Database | Giant Excel spreadsheet where everything is stored |
| Server | A computer that's always on and responds to requests |
| Deploy / Deployment | Like publishing an update on your phone |
| Branch (git branch) | A draft of the document, separate from the official version |
| Test / Check | An automatic check that verifies nothing is broken |
| Technical proposal | A written plan of "what we're going to build and why" |
| Task / Task | An item on the team's to-do list |
| Environment variable | A secret password or configuration the program needs to work |
| Architecture | How the system's pieces are organized |

## Sections to Include and Detail Level

| Section | Level | Instruction |
|---|---|---|
| What is this project? | Maximum | Explain as if telling someone in an elevator. What problem it solves. For whom. With what result. |
| How to set up the project | Only if applicable | If the person needs to run something, include commands with each one explained in simple language. If not applicable, omit. |
| System Architecture | Minimum | Describe the system as parts of a machine or building. "There are three main parts: what the user sees (like the facade), what processes requests (like the kitchen), and what stores data (like the warehouse)." |
| Main Endpoints | Very low | Only mention the most important "actions" the system can do, in user language: "The system can register users, process payments, send notifications." |
| Key Data Models | Omit | Do not include. Too technical for this audience. |
| Current Project Status | High | Explain what's being built now and what's ready. Use progress language, not technical. |
| Team Agreements (DoR/DoD) | Medium | Explain in simple language: "The team has two checklists. One to know when something is ready to start. Another to know when something is really finished." |
| Recent Activity | Medium | Last 5 changes, with descriptions in simple language of what changed. |
| Suggested First Steps | Maximum | 5 very concrete, numbered steps, without ambiguity. Each step with a sentence about "why this matters." |
| Resources and Documentation | Minimum | Only 3 resources maximum, with explanation of what each one is for. |

## Document Structure

The document must start with this introduction before any section:

```markdown
# 👋 Welcome to the Team

> This document exists so you can quickly understand what this project does and how the team works.
> You don't need to know how to program to understand it. It's written in simple language, on purpose.
> If something doesn't make sense, that's a problem with the document — not with you. Ask the team to improve it.
```

## First Steps — Simple Template

1. [ ] **First** — Read this entire document from beginning to end (yes, all of it). Take an hour if needed.
2. [ ] **Second** — Ask someone on the team to show you the system running live. Seeing is understanding.
3. [ ] **Third** — Read what the team is building right now. It's in `.quinoto-spec/proposals/`.
4. [ ] **Fourth** — Ask without fear. In this team, questions make the work better.
5. [ ] **Fifth** — Find your first contribution: something small you can do to understand how the process works.

## What to NEVER Include in This Mode

- Terminal commands without explanation.
- Complex technical diagrams.
- Tables with more than 4 columns.
- Undefined acronyms.
- More than 3 levels of nesting in lists.
- Any code block that isn't absolutely essential.
