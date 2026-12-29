---
name: quinotospec-brainstorm
description: Brainstorm a product/technical idea before create-proposal — mixes PRD and RFC, always runs Party Mode, and uses discovery + changelog as knowledge base
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.brainstorm` command delegates here by file.

# Skill: Brainstorm

Objective: run a structured brainstorming session **before** `/quinotospec.create-proposal`. The output is a Brainstorm Brief that blends PRD thinking (problem, users, value, success) with RFC thinking (technical context, options, impact, risks) and is ready to feed a proposal.

This workflow is **exploratory but disciplined**: it captures options, evidence, decisions and open questions; it does not produce implementation tasks.

## Output language

All brainstorm content (headings, questions, analysis, tables, recommendations) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

## Required input

- `TOPIC`: the idea, problem, opportunity or change to brainstorm. Comes from `$ARGUMENTS`.

If `TOPIC` is missing or empty, ask: "What idea/problem do you want to brainstorm before creating a proposal?" and wait for the answer.

## Flags

| Flag | Description |
|------|-------------|
| `--agents <list>` | Comma-separated agents for the Party Mode council. Default: auto-select 3-4 based on topic. |
| `--rounds <N>` | Party Mode rounds (default: 2). |
| `--audience <text>` | Primary audience/persona context (e.g. "B2B developers", "end users", "internal ops"). |
| `--output <path>` | Output directory override. Default: `.quinoto-spec/brainstorms/{{DATE_PREFIX}}-{{SLUG}}/`. |
| `--no-save` | Keep the result in session only; do not write files until the user explicitly confirms save. |

**Party Mode is mandatory.** This skill always runs a Party Mode debate; there is no flag to disable it.

---

## Step 0 — Preconditions and context load (MANDATORY)

1. **Config/language**
   - Read `.quinoto-spec/config.yaml` if it exists and resolve `output_language`.
   - If missing, use English (do not block the brainstorm for missing config).

2. **Discovery as knowledge base (required source)**
   - Read `.quinoto-spec/discovery/` and use it as primary context:
     - `01-stack-profile.md` — stack/constraints
     - `02-overview.md` — product/system context
     - `03-architecture.md` — architecture and flows
     - `04-endpoints-and-openapi.md` — contracts/endpoints
     - `05-data-and-services.md` — data/services/integrations
     - `06-devops-ci-security.md` — delivery/security constraints
     - `07-findings-and-recommendations.md` — debt/risks/opportunities
     - `08-product-and-agreements.md` — product vision, KPIs, DoR/DoD
   - If discovery is missing or clearly stale/placeholder, warn the user and recommend `/quinotospec.discovery` or `/quinotospec.refresh-discovery`, but continue with available evidence.
   - If `08-product-and-agreements.md` has no real DoR/DoD content, record a warning in the brief (`Product agreements not defined yet`) — do not block brainstorming, but make it explicit because `/quinotospec.create-proposal` will block later.

3. **Changelog as knowledge base (required source)**
   - Run:
     ```bash
     python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json
     ```
   - Use recent entries (latest 20-30, or `--days` equivalent view) to understand:
     - recent decisions and delivered changes
     - naming/prefix patterns
     - unresolved follow-ups or reverted directions
   - If changelog is unavailable, continue but record the limitation.

4. **Optional context enrichment (if available)**
   - If `.quinoto-spec/mimir/index.json` exists, run:
     ```bash
     python3 agent-dist/skills/quinotospec-mimir/search.py --root . "{{TOPIC}}" --cite
     ```
     Use top relevant citations as evidence.
   - Scan active proposals under `.quinoto-spec/proposals/` (exclude `_archived/`) for overlaps/conflicts with the topic.

5. **Build a Context Pack (internal, then summarized in output)**
   - Facts from discovery (with file references)
   - Recent relevant changelog entries
   - Active proposal overlaps/conflicts
   - Known constraints (stack, security, CI, product agreements)
   - Unknowns / missing evidence

Do not invent facts. When evidence is missing, mark it as `Unknown` or `Assumption`.

---

## Step 1 — Frame the brainstorm (interactive, lightweight)

Ask only what is needed; do not interrogate unnecessarily. Prefer one question at a time.

1. Confirm topic:
   - "I'm going to brainstorm: **{{TOPIC}}**. Is this the right scope?"
2. Audience (if not passed via `--audience`):
   - "Who is the primary audience/user for this?" (allow "unknown")
3. Desired outcome:
   - "What would a good outcome from this brainstorm be?" (e.g. clarity, options, go/no-go, proposal-ready brief)

If the user already provided this information in `$ARGUMENTS`, do not ask again.

---

## Step 2 — Party Mode debate (MANDATORY)

Run Party Mode before drafting the brief.

1. **Resolve agents**
   - If `--agents` is provided, use those agents (validate they exist).
   - Otherwise auto-select 3-4 agents based on topic:
     - Product/feature/value → architect, test-writer, security-auditor, devops-engineer (pick most relevant 3-4)
     - Architecture/refactor → architect, refactor-specialist, test-writer, performance-optimizer
     - Security/risk/compliance → security-auditor, architect, devops-engineer, test-writer
     - Performance/scale → performance-optimizer, architect, devops-engineer, test-writer
     - Docs/process/onboarding → doc-writer, architect, test-writer
     - Default → architect, security-auditor, test-writer

2. **Run Party Mode with the Context Pack**
   - Invoke:
     ```
     @quinotospec.party-mode "{{TOPIC}}" --agents {{AGENT_LIST}} --rounds {{ROUNDS}} --focus "Pre-proposal brainstorm: problem framing, options, risks, and recommendation"
     ```
   - The Party Mode context MUST include the Context Pack summary from Step 0 (discovery facts + recent changelog + overlaps + constraints).
   - If Party Mode asks for operational confirmations, answer them consistently with this workflow.
   - Do not skip the debate. If subagent mode is unavailable, use the default voiced mode.

3. **Capture the result**
   - Keep the transcript/summary in session.
   - Extract:
     - consensus points
     - dissent/alternatives
     - risks and blind spots
     - recommended direction
     - open decisions/questions

---

## Step 3 — Synthesize the Brainstorm Brief (PRD + RFC mix)

Create a brief that combines product and technical framing.

### Output location

- Default directory: `.quinoto-spec/brainstorms/{{DATE_PREFIX}}-{{SLUG}}/`
- Files:
  - `brainstorm.md` — main brief
  - `party-analysis.md` — Party Mode transcript/summary (or a link/reference if saved elsewhere)

`DATE_PREFIX`: current date `YYYY-MM-DD`.
`SLUG`: kebab-case slug derived from the topic.

Create the directory if needed.

### brainstorm.md structure

```markdown
---
artifact: brainstorm
id: BRS-{{DATE_PREFIX}}-{{SLUG}}
topic: {{TOPIC}}
date: {{DATE_PREFIX}}
status: draft
audience: {{AUDIENCE_OR_UNKNOWN}}
party_mode: required
agents: [{{AGENT_LIST}}]
sources:
  - .quinoto-spec/discovery/
  - .quinoto-spec/changelog (contract.py changelog --json)
---

# Brainstorm: {{TITLE}}

## 1. Executive Summary
- Problem/opportunity
- Proposed direction (if any)
- Why now / expected value

## 2. Context Base (Evidence)
### Discovery highlights
- [Fact] ... (source: .quinoto-spec/discovery/0X-*.md)

### Recent changelog signals
- [Recent] ... (source: changelog entry/date)

### Active proposal overlaps / conflicts
- None / list with path and why it overlaps

## 3. Problem & User Perspective (PRD lens)
### Target users / personas
| Persona | Need | Pain point |
|---------|------|------------|

### Problem statement
- Current situation
- Impact

### Goals / success signals
| Goal | Signal / KPI | Target / Direction |
|------|--------------|--------------------|

### Out of scope (for now)
- ...

## 4. Technical Framing (RFC lens)
### Current system/context
- Relevant stack/architecture/contracts/data constraints

### Candidate options
| Option | Description | Pros | Cons | Risk |
|--------|-------------|------|------|------|

### Recommended direction
- Recommendation
- Why this over alternatives
- Trade-offs accepted

## 5. Party Mode Synthesis (MANDATORY)
### Participating agents
- ...

### Consensus
- ...

### Dissensus / productive friction
- ...

### Risks and blind spots
- ...

### Open decisions (need human/product input)
- [ ] ...

## 6. Impact & Risks
### Technical impact
- Services/domains/APIs/data/CI/security impact

### Risks and mitigations
| Risk | Impact | Mitigation |
|------|--------|------------|

## 7. Validation / MVP slice
- Smallest valuable slice to validate
- How to validate (metric, test, user signal)

## 8. Proposal Seed (input for create-proposal)
### Proposed proposal title
- ...

### Suggested scope
- In scope:
- Out of scope:

### Suggested affected services/domains
- ...

### Candidate acceptance criteria
- [ ] ...

### Suggested next command
- `/quinotospec.create-proposal "{{PROPOSAL_SEED}}" --party`
  (adjust/remove `--party` only if the user explicitly wants no extra party run; brainstorm already ran Party Mode)

## 9. Final Recommendation
- Go / No-Go / Needs-Discovery / Needs-Spike
- Rationale
- Next step
```

Rules for the brief:
- Ground claims in discovery/changelog evidence when possible.
- Separate **facts**, **assumptions**, and **decisions**.
- Keep options concrete; avoid generic brainstorming fluff.
- If the topic is too broad, propose a narrower MVP slice.

---

## Step 4 — Confirm before writing

Before writing files (unless user explicitly asked to save directly):

1. Show a short summary:
   - Topic
   - Agents used
   - Main recommendation (Go/No-Go/Needs-Discovery/Needs-Spike)
   - Key risks/open decisions
   - Output path
2. Ask: "Do you confirm I should save this brainstorm brief? (yes/no)"
3. If no, revise in-session and ask again.

If `--no-save` was passed, do not write files; offer the summary and the draft content in session.

---

## Step 5 — Save and handoff

1. Write `brainstorm.md` (and `party-analysis.md` when available/saved).
2. Report saved paths.
3. Suggest next step based on outcome:
   - **Go** → `/quinotospec.create-proposal "{{PROPOSAL_SEED}}"` (brainstorm already contains party analysis; do not force another party unless useful)
   - **Needs-Discovery** → `/quinotospec.discovery` or `/quinotospec.refresh-discovery`
   - **Needs-Spike** → create a small technical spike task/proposal note
   - **No-Go** → record rationale and stop

---

## MANDATORY Final Instruction (Changelog)

Once the brainstorm is saved (or explicitly finalized in no-save mode with user confirmation), you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Brainstorm Created: {{TITLE}}
- **Summary**: Generated brainstorm brief for '{{TOPIC}}' in `.quinoto-spec/brainstorms/{{DATE_PREFIX}}-{{SLUG}}/brainstorm.md`. Party Mode: {{AGENT_LIST}}. Recommendation: {{GO_NO_GO}}. Sources: discovery + changelog.
