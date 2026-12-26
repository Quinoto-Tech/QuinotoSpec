---
name: quinotospec-stack-discovery
description: Generate consolidated stack discovery documentation for projects distributed across multiple sub-folders
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.stack-discovery` command delegates here by file.

# Skill: Stack Discovery

This workflow consolidates discoveries from multiple sub-projects into a single `.quinoto-spec/discovery/`.

**MANDATORY Precondition**: All folders under root must contain `*/.quinoto-spec/discovery/`. If not, **stop the process** and list which folders are missing discovery so the user can run `quinotospec.discovery` on each one.

---

## Step 0 — Service inventory

Before starting, scan the root and list all folders containing `/.quinoto-spec/discovery`. For each one, read the `**Discovery Date:**` field in its `01-stack-profile.md`. Generate the inventory:

| Service | Path | Main Stack | Discovery Date | Status |
| --- | --- | --- | --- | --- |
| [name] | [relative path] | [language/framework] | [YYYY-MM-DD] | ✅ Fresh / ⚠️ Stale |

Mark as **⚠️ Stale** if the `Discovery Date` is more than **30 days** old (or if the field doesn't exist).

**If there are services with ⚠️ Stale discovery:**
- Notify the user: *"The following services have outdated discovery: [list]. It is recommended to run `@quinotospec.refresh-discovery` for each one before consolidating."*
- Wait for user confirmation:
  - **Option A — Refresh first (recommended)**: For each stale service, run the `quinotospec.refresh-discovery` workflow passing the corresponding `SERVICE_PATH`. Continue with consolidation once all are fresh.
  - **Option B — Consolidate anyway**: Continue with current data and document in `02-overview.md` which services have potentially outdated discovery.

This inventory is documented at the beginning of the consolidated files and in the changelog.

---

## Consolidated file generation

Explore the full project and generate 8 independent Markdown files in `.quinoto-spec/discovery/` with the following EXACT names:
- 01-stack-profile.md
- 02-overview.md
- 03-architecture.md
- 04-endpoints-and-openapi.md
- 05-data-and-services.md
- 06-devops-ci-security.md
- 07-findings-and-recommendations.md
- 08-product-and-agreements.md

**General instructions (apply to all files):**
- Write in clear, professional format.
- Each file should start with an H1 title and list the consolidated services.
- Use subsections (H2/H3) to organize findings: Summary, Detail, Recommendations.
- Include listing of project folders under the general root.
- **Always generate sequence diagrams in Mermaid** (`sequenceDiagram`) for main flows between services. For diagrams that cannot be inferred with certainty, use a placeholder indicating what it should contain.
- Generate actionable and concise content: checklists, suggested commands, and priorities (high/medium/low).

---

### 1) 01-stack-profile.md
- Read all `*/.quinoto-spec/discovery/01-stack-profile.md`.
- Generate a **comparative stack table** per service:

| Service | Language | Framework | Version | Package Manager | Test Runner |
| --- | --- | --- | --- | --- | --- |

- Detect and document **inconsistencies**: different versions of the same language, incompatible tools, lack of standardization between services.
- **Auto-standardization**: If 2 or more stack inconsistencies are detected between services, notify the user and suggest running `@quinotospec.create-proposal` with the description: *"Stack Standardization — [inconsistency detail]"* to automatically generate a standardization proposal.

### 2) 02-overview.md
- Read all `*/.quinoto-spec/discovery/02-overview.md`.
- Executive summary of the distributed system: what each service does, its role, and how they relate.
- Quick list of risks and critical points identified at the global level.

### 3) 03-architecture.md
- Read all `*/.quinoto-spec/discovery/03-architecture.md`.
- **Consolidated sequence diagram** (`sequenceDiagram`) showing how ALL services communicate with each other, including any type of persistence. **Do not include external services in this diagram.**
- Separate **External Services** section (those not in root but referenced in sub-project architecture files).
- Expand and unify existing sequence diagrams from individual files.
- Reusable components and cross-service internal integrations.

### 4) 04-endpoints-and-openapi.md
- Read all `*/.quinoto-spec/discovery/04-endpoints-and-openapi.md`.
- Consolidate all endpoints by service.
- **Detect overlaps**: same routes exposed by more than one service with different contracts.
- Quick list of risks (endpoints without authentication, duplicate routes, contract inconsistencies).

### 5) 05-data-and-services.md
- Read all `*/.quinoto-spec/discovery/05-data-and-services.md`.
- Consolidate data models and external services by sub-project.
- **Detect data duplication**: similar or same-named entities across different services.
- Quick list of risks and critical points identified.

### 6) 06-devops-ci-security.md
- Read all `*/.quinoto-spec/discovery/06-devops-ci-security.md`.
- Consolidate CI/CD configurations and security practices.
- **Verify consistency between services**: Do they all use the same pipeline? Are secret management practices uniform?
- Quick list of detected vulnerabilities and cross-service remediation priorities.

### 7) 07-findings-and-recommendations.md
- Read all `*/.quinoto-spec/discovery/07-findings-and-recommendations.md`.
- Consolidate all individual findings.
- **Add a cross-service inconsistencies section** detected in previous steps (stack, endpoints, data, security).
- Prioritized list of recommendations with suggested owner per service.

### 8) 08-product-and-agreements.md
- Read all `*/.quinoto-spec/discovery/08-product-and-agreements.md`.
- Consolidate the global product vision: common objectives, shared KPIs and cross-cutting agreements.

---

## Final Step — Dependency Graph

Once the 8 files are generated, run the `quinotospec.dependency-graph` workflow to generate `.quinoto-spec/discovery/09-dependency-graph.md` with the inter-service dependency map and contract drift detection.

---

**MANDATORY Final Instruction (Changelog):**
Once file generation is complete, you MUST execute the `quinotospec-update-changelog` skill.
- **Action Title**: Stack Discovery Consolidated
- **Summary**: Consolidated discovery of N services ([list of names]) into `.quinoto-spec/discovery/`.
