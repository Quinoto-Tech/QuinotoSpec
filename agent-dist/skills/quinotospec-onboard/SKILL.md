---
name: quinotospec-onboard
description: Generates a role-personalized onboarding document for new team members, based on discovery and current project status.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.onboard` command delegates here by file.

This workflow reads the project's existing documentation and generates a complete, contextualized, and actionable onboarding file so a new person can get up to speed without depending on another teammate.

## Output language

All onboarding content (sections, explanations, instructions, examples) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

**Optional Parameters:**
- `ROLE`: Role of the team member. If not provided, the workflow **will ask** before continuing.

---

## Step 0 — Role Selection (MANDATORY before continuing)

If the user **did not provide** the `ROLE` parameter, stop execution and present the following selection menu:

---

> **For which role should we generate the onboarding?**
>
> Choose an option:
>
> **1. General**
> Balanced view of the project. For someone who doesn't have a defined role yet or needs a complete overview.
>
> **2. Developer**
> Technical focus: architecture, setup, code, tests, and team workflow.
>
> **3. Product / Business**
> Focus on what's being built, why, team agreements, and roadmap. No technical details.
>
> **4. Support**
> Focus on system behavior, endpoints, external services, and incident identification.
>
> **5. I have a very low IQ and need to understand**
> Extremely simple language, real-world analogies, no technical jargon. For anyone without technical background.
>
> **6. Other**
> Enter the role name and the agent will ask for additional specifications.

---

Wait for the user's response before continuing.

### If they choose options 1–5:
- Register the selected ROLE internally (see mapping table below).
- Continue to Step 1.

### If they choose option 6 — "Other":
1. Ask the user:
   > "What's the role name? (e.g., `Data Analyst`, `Scrum Master`, `Legal`, `Investor`)"
2. Register the entered name as `ROL_CUSTOM`.
3. Ask for additional specifications:
   > "Tell me a bit more about this role to personalize the document:
   > - What does this person need to understand about the project?
   > - Which sections are most important for them? (e.g., data, processes, metrics, user flows)
   > - Is there anything that should definitely NOT be included?
   > - Do they have technical knowledge or are they a non-technical profile?"
4. Register the specifications as `ROL_SPECS`.
5. Continue to Step 1 using `ROL_SPECS` as the generation guide instead of a predefined skill.

### Role to Skald Mapping Table

| Option | ROLE | Invocation |
|---|---|---|
| 1 | General | `quinotospec-skald --role general` |
| 2 | Developer | `quinotospec-skald --role developer` |
| 3 | Product / Business | `quinotospec-skald --role product` |
| 4 | Support | `quinotospec-skald --role support` |
| 5 | Simple | `quinotospec-skald --role simple` |
| 6 | Custom (`ROL_CUSTOM`) | No fixed role — use `ROL_SPECS` as instructions |

**Critical instruction**: Once the ROLE is determined, invoke `quinotospec-skald --role {{ROLE}}` (see `skills/quinotospec-skald/SKILL.md`) **before collecting context**. Skald generates the document from a single source of onboarding logic (avoids maintaining 5 nearly identical skills) with the sections, detail level, and tone corresponding to the role. The 5 legacy `quinotospec-onboard-{role}` skills still exist as compatibility shims that delegate to Skald, but this workflow no longer invokes them directly.

---

## Step 1 — Verify Prerequisites

1. Verify that the `.quinoto-spec/discovery/` directory exists. If not → **stop execution** and notify the user:
   > "The `.quinoto-spec/discovery/` directory was not found. Run `@quinotospec.discovery` first to generate the project context."

2. Verify that at least the files `01-stack-profile.md` and `02-overview.md` exist inside `.quinoto-spec/discovery/`. If any are missing → warn, but continue with what's available.

3. Read the `Discovery Date` in `01-stack-profile.md`. If it's more than 30 days old → include a visible warning in the generated document:
   > "⏰ **Warning**: The discovery is more than 30 days old. Some data may be outdated. Consider running `@quinotospec.refresh-discovery`."

---

## Step 2 — Context Collection

Read the available discovery files. The selected role's skill indicates **what to extract** from each file and how much detail to include.

**Discovery sources (`.quinoto-spec/discovery/`):**

| File | What to Extract |
|---|---|
| `01-stack-profile.md` | Language, frameworks, package manager, test runner, dev/build/test commands |
| `02-overview.md` | What the project does, folder structure, environment prerequisites |
| `03-architecture.md` | Architecture description, main components, design patterns |
| `04-endpoints-and-openapi.md` | Main endpoints, authentication |
| `05-data-and-services.md` | Key data models, integrated external services |
| `06-devops-ci-security.md` | Required environment variables, CI/CD pipeline, deployment commands |
| `08-product-and-agreements.md` | Team DoR/DoD, product vision |

**Project status sources:**

- Scan `.quinoto-spec/proposals/` (exclude `_archived/`): extract title, status, priority, and affected services from each `proposal.md`.
- For each active proposal, search for `*_tasks.md` files and count `[ ]` vs `[x]` tasks.
- Read `.quinoto-spec/prefix-registry.md` to list active prefixes.
- Run `@quinotospec.changelog-view --limit 10` for recent activity (auto-detects v1/v2 format).

> **Important**: The role's skill indicates how many changelog entries to include, which proposals are relevant, and how to present the information.

---

## Step 3 — Generate Onboarding Document

Create the file `.quinoto-spec/onboarding-{{ROLE_SLUG}}-{{DATE}}.md` where:
- `ROLE_SLUG` is the role in kebab-case (e.g., `developer`, `product-business`, `support`, `general`, `simple`, or the custom name).
- `DATE` has format `YYYYMMDD`.

**The document must strictly follow the instructions of the skill loaded in Step 0.**

For ROLE = "Other" (custom), apply the `ROL_SPECS` provided by the user as the generation guide.

Base structure of the document (the skill may expand, reduce, or omit sections):

---

```markdown
# 👋 Onboarding Guide — [PROJECT NAME]

> **Role**: [Selected ROLE]
> **Generated**: [DATE]
> **Discovery base**: [Discovery Date from 01-stack-profile.md]

---

## 🗺️ What is this project?

[Executive summary of 3-5 sentences extracted from 02-overview.md: what the system does, for whom, in what language/platform it runs.]

---

## 🛠️ How to Set Up the Project

### Prerequisites
[List of tools, versions, and required access, extracted from 02-overview.md and 06-devops-ci-security.md]

### Required Environment Variables
[List of sensitive variables detected in 06-devops-ci-security.md. Indicate which are mandatory and where to obtain them.]

```bash
# Copy the example file
cp .env.example .env
# Fill in the values marked with ⚠️
```

### Basic Commands
```bash
# Install dependencies
[install command]

# Run in development
[dev command]

# Run tests
[test command]

# Production build
[build command]
```

---

## 🏗️ System Architecture

[Description of 2-4 paragraphs extracted from 03-architecture.md: layers, main modules, design pattern, responsibilities.]

### Key Components

| Component | Responsibility | Technology |
|---|---|---|
| [name] | [what it does] | [tech] |

[Include the Mermaid diagram from 03-architecture.md if it exists.]

---

## 📡 Main Endpoints

[Summary table with the most important endpoints from 04-endpoints-and-openapi.md. No more than 10 rows; prioritize the most frequently used.]

| Method | Route | Description | Auth Required |
|---|---|---|---|
| GET | /example | Description | Yes / No |

---

## 🗄️ Key Data Models

[Description of the most important models/tables/collections from 05-data-and-services.md. Maximum 5 models, with their main fields.]

---

## 🔄 Current Project Status

### Active Proposals

| Prefix | Proposal | Status | Priority | Progress | Services |
|---|---|---|---|---|---|
| [PREFIX] | [Name] | [🟡/🟢/✅] | [P1/P2/P3] | [X/Y tasks] | [services] |

### Pending Tasks (next to execute)

[List up to 10 tasks with `[ ]` status from the highest priority active proposals, with their ID, description, and source proposal.]

| Task ID | Description | Story | Proposal |
|---|---|---|---|
| TSK-XXX-001 | [description] | US-XXX-001 | [slug] |

---

## 📋 Team Agreements

### Definition of Ready (DoR)
[Extracted from 08-product-and-agreements.md. If empty, indicate: "⚠️ The team hasn't defined these agreements yet. See `.quinoto-spec/discovery/08-product-and-agreements.md`."]

### Definition of Done (DoD)
[Same as DoR.]

---

## 📅 Recent Activity

[Last 10 changelog entries, showing date, action title, and brief summary.]

| Date | Action | Summary |
|---|---|---|
| YYYY-MM-DD | [title] | [summary] |

---

## 🧭 Suggested First Steps

[Based on the provided ROLE (if it exists) and active proposals, generate a list of 5-7 concrete recommended actions for the first week:]

1. [ ] Set up the project locally and run tests (`[test command]`).
2. [ ] Read the highest priority active proposal in `.quinoto-spec/proposals/`.
3. [ ] Review the team agreements in `.quinoto-spec/discovery/08-product-and-agreements.md`.
4. [ ] Run `@quinotospec.status` to see the project dashboard.
5. [additional tasks based on ROLE and active proposals]

---

## 📚 Resources and Documentation

| Resource | Location |
|---|---|
| Full Discovery | `.quinoto-spec/discovery/` |
| Technical proposals | `.quinoto-spec/proposals/` |
| Change history | `.quinoto-spec/changelog/` (v2) or `.quinoto-spec/quinoto-spec-changelog.md` (v1) |
| Prefix registry | `.quinoto-spec/prefix-registry.md` |
| Project dashboard | `PROJECT_STATUS.md` (if it exists) |
| Agent commands | See `AGENTS.md` at the root |

---

_Generated by `@quinotospec.onboard` · QuinotoSpec_
```

---

## Step 4 — Final Notification

When finished, notify the user:

> "✅ Onboarding document generated at `.quinoto-spec/onboarding-{{ROLE_SLUG}}-{{DATE}}.md`.
> You can share it directly or open it to personalize it before sending."

---

**MANDATORY Final Instruction (Changelog):**
Once the document is generated, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Onboarding Generated — ROLE: {{ROLE}}
- **Summary**: Generated onboarding document at `.quinoto-spec/onboarding-{{ROLE_SLUG}}-{{DATE}}.md` for role "{{ROLE}}". Based on discovery from [Discovery Date].
