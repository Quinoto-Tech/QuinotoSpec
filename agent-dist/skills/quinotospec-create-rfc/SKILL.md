---
name: quinotospec-create-rfc
description: Create a Request for Comments (RFC) in conversational mode, compatible with create-tasks --from-rfc
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.create-rfc` command delegates here by file.

# Skill: Create Rfc

Objective: create a new RFC using the official template, guiding the user with iterative questions and leaving it ready to derive a QuinotoSpec proposal.

## Output language

All RFC content (sections, questions, answers, analysis, recommendations) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

**Flags:**
- `--party [agents]`: Run Party Mode with specified agents during the Context and Proposal phase. The multi-agent debate enriches the RFC with cross-perspectives.
- `--party-rounds <N>`: Number of party rounds (default: 2)

Main rule:
- The flow is interactive: ask one thing at a time, wait for the answer and confirm before proceeding.
- If the user has already provided a piece of data, do not ask again.
- If information is missing, do not generate the file until final confirmation.

Mandatory questions (in this order):
1. `TITLE`: "What is the RFC title?"
2. `SLUG`: propose kebab-case based on the title and ask: "Use this slug: <slug>?"
3. `AUTHOR`: "Who is the responsible author?"
4. `REVIEWERS`: "Who are the reviewers? (comma-separated)"
5. `REFERENCE`: "Which issue/ticket/document references it?"
6. `PRIORITY`: "Suggested priority? (P1/P2/P3)"
7. `COMPLEXITY`: "Estimated complexity? (Low/Medium/High)"
8. `AFFECTED_SERVICES`: "Which services does it impact? (comma-separated)"
9. `PREFIX` (for tasks): "What is the QuinotoSpec prefix for story/task IDs (format `MNEM-xxxx`, e.g. `AUTH-a1b2`)? It must be in `.quinoto-spec/prefix-registry.md` or agreed upon before registering it."

Mandatory final confirmation:
- Before writing files, show summary:
  - Title
  - Slug
  - Author
  - Reviewers
  - Reference
  - Priority
  - Complexity
  - Affected services
  - QuinotoSpec prefix (US/TSK)
- Ask: "Do you confirm I should generate the RFC with this data? (yes/no)"
- If the answer is "no", correct only the indicated fields and confirm again.

**Party Mode (optional, only if `--party`):**

If the user passed `--party`, run Party Mode after confirmation and before generating the RFC:

1. **Resolve agents:**
   - If `--party` includes a list, use those.
   - If `--party` without agents, auto-select based on the RFC proposal:
     - Architecture RFCs → architect, devops-engineer, performance-optimizer
     - Security RFCs → security-auditor, architect, devops-engineer
     - Feature RFCs → architect, test-writer, security-auditor
     - Default → architect, security-auditor, test-writer

2. **Run Party Mode:**
   @quinotospec.party-mode "RFC: {{TITLE}}" --agents {{AGENT_LIST}} --rounds {{PARTY_ROUNDS}} --output .quinoto-spec/rfc/{{RFC_ID}}-{{SLUG}}-party.md

3. **Incorporar conclusions into the RFC:**
   - Party consensus → enriches `1. Context` and `4. Proposal`
   - Identified risks → feeds `8. Risks and mitigations`
   - Dissensus → documented in a `Party Mode Insights` sub-section within `4. Proposal`
   - Recommendations → `9. Test plan`

RFC generation:
1. Use the base template `agent-dist/templates/rfc-template.md`.
2. Run `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` before materializing the RFC or its stories.
3. Generate `RFC_ID` with format `RFC-YYYYMMDD-{{SLUG_UPPER}}` (example: `RFC-20260427-FEATURE-FLAGS`).
3. If `.quinoto-spec/rfc/` does not exist, create it.
4. Create `.quinoto-spec/rfc/{{RFC_ID}}-{{SLUG}}.md`.
5. Replace template placeholders:
   - `{{RFC_ID}}`
   - `{{TITLE}}`
   - `{{SLUG}}`
   - `{{AUTHOR}}`
   - `{{DATE}}` (YYYY-MM-DD)
   - `{{REVIEWERS}}`
   - `{{REFERENCE}}`
   - `{{PRIORITY}}`
   - `{{COMPLEXITY}}`
   - `{{AFFECTED_SERVICES}}`
   - `{{PREFIX}}` (if the template declares it; otherwise, the prefix only goes in the User Stories section of step 9).
6. Read consolidated discovery as minimum context base:
   - `.quinoto-spec/discovery/02-overview.md`
   - `.quinoto-spec/discovery/03-architecture.md`
   - `.quinoto-spec/discovery/04-endpoints-and-openapi.md`
   - `.quinoto-spec/discovery/07-findings-and-recommendations.md`
   - `.quinoto-spec/discovery/08-product-and-agreements.md`
7. Complete the RFC with interactively gathered data + discovery (do not leave it in placeholders):
   - `1. Context`: concrete current problem of the stack/service.
   - `2. Objective`: expected measurable outcome.
   - `4. Proposal`: initial technical solution coherent with current architecture.
   - `6. Technical impact`: impacted services, contracts and dependencies.
   - `7. Implementation plan`: initial phases and suggested order.
   - `8. Risks and mitigations`: at least 3 real risks with mitigation.
   - `9. Test plan`: unit/integration/e2e and success criterion.
8. Keep section structure intact and complete the "Proposal Seed" section so `quinotospec.create-proposal` can use this RFC as direct input.
9. **Mandatory for `quinotospec.create-tasks`**: Include at the end of the RFC (before appendices if any) the section with the **exact** heading:

   `## User Stories (input for create-tasks)`

   Minimum content:
   - `**Proposal ID:** {{PROPOSAL_ID}}`
   - `**Prefix:** {{PREFIX}}`
   - `**Status:** proposed`
   - A table with the same format as `quinotospec.create-user-stories` (columns: ID, User Story, Acceptance Criteria, Priority, Estimation, Service). IDs must follow `US-{{PREFIX}}-001`, `US-{{PREFIX}}-002`, etc. (if the prefix is `AUTH-a1b2`, the first ID is `US-AUTH-a1b2-001`).

10. Send the user the final path of the generated RFC, a 3-bullet summary with key decisions, and the **suggested command line** to generate tasks:

   `@quinotospec.create-tasks --from-rfc .quinoto-spec/rfc/{{RFC_ID}}-{{SLUG}}.md`

   (adjust the path to the actual file created in step 4).

Expected result:
- The user is guided step by step and validates data before creating the file.
- RFC created in `.quinoto-spec/rfc/` with uniform structure, non-empty initial content and compatible with derivation to proposal.
- The `## User Stories (input for create-tasks)` section allows running `quinotospec.create-tasks --from-rfc <path-to-rfc.md>` without going through `proposal.md` / `user-stories.md` in a proposal folder first.
