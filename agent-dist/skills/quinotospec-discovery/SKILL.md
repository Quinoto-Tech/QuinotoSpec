---
name: quinotospec-discovery
description: Generate project discovery documentation in .quinoto-spec/discovery
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.discovery` command delegates here by file.

# Skill: Discovery

Explore the complete project and generate 8 independent Markdown files inside .quinoto-spec/discovery with the following EXACT names (within the project):
- 01-stack-profile.md
- 02-overview.md
- 03-architecture.md
- 04-endpoints-and-openapi.md
- 05-data-and-services.md
- 06-devops-ci-security.md
- 07-findings-and-recommendations.md
- 08-product-and-agreements.md

## Output language

All discovery documentation must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

General instructions (apply to all files):
- Write in the language configured in `output_language` (default: English), in a clear and professional format.
- Each file must begin with an H1 title, a brief description and a "save path" at the beginning, for example: "Save to: .quinoto-spec/discovery/02-overview.md".
- Use subsections (H2/H3) to organize findings: Summary, Detail, Steps to reproduce/execute, Recommendations.
- Include listings of relevant files/folders with relative paths, commands to run the application (dev/build/test), and output examples when applicable.
- **Always generate Mermaid sequence diagrams** (`sequenceDiagram`) for the main system flows (e.g. endpoint request/response, authentication flows, external integrations). For architecture or ER diagrams that cannot be inferred with certainty, use a placeholder indicating what it should contain.
- Generate actionable and concise content: checklists, suggested commands, and priorities (high/medium/low).
- Detect and document frameworks, libraries and versions (package.json, requirements, etc.).
- Detect and document automated tests: **detected types** (unit, integration, e2e), **how to run them**, **current coverage** if measurable (e.g. `--coverage`), and **which critical areas lack tests**.
Content per file:

1) 01-stack-profile.md
- **Required Skill**: Run the `quinotospec-stack-detect` skill first.
- Precise identification of the technology stack (Language, Frameworks, Package Manager, Test Runner).
- Detail detected Coding Standards (e.g. Service Layer, Hooks, etc.).

2) 02-overview.md
- Executive summary of the project (what it does, context, language/platform).
- Repository information: main folder structure and entry files.
- Basic commands (dev, build, test) and environment prerequisites.
- Quick list of identified risks and critical points.

3) 03-architecture.md
- Conceptual diagram (Mermaid placeholder) and architecture description (layers, modules, responsibilities).
- Observed design pattern(s).
- **Real Mermaid sequence diagram** (`sequenceDiagram`) showing the data flow between main components: client → controller/router → service → repository/DB. If there are external integrations, include them.
- Reusable components and internal integrations.

4) 04-endpoints-and-openapi.md
- Map of detected REST and GraphQL endpoints (path, method, parameters, expected response).
- Generate a minimal OpenAPI/Swagger (YAML or JSON) with the main detected endpoints and request/response examples.
- Notes on authentication/authorization for endpoints.
- Recommendations for API integration testing.

5) 05-data-and-services.md
- Database and schema documentation (main tables/collections, important fields).
- Integrated external services and their purposes (APIs, providers, SDKs).
- Global state structure (if applicable) and data models.
- Migration scripts, seeds, and data access (how to run them).

6) 06-devops-ci-security.md
- Development environment configuration and required sensitive variables.
- Detected CI/CD pipelines (GitHub Actions, GitLab CI, etc.) and deployment steps.
- Detected automation scripts and cron jobs.
- Quick review of security practices (secret management, CORS policies, validations).
- **Dependency audit**: run or document the audit command corresponding to the stack (`npm audit`, `pip-audit`, `bundle audit`, etc.) and list critical or high vulnerabilities found with their CVE if available.
- Backup, versioning and recovery strategies for data and deployments.

7) 07-findings-and-recommendations.md
- Detailed findings report: vulnerabilities, technical debt, improvement points (prioritized).
- Suggestions for immediate actions and improvement roadmap (short, medium, long term).
- Possible performance and accessibility optimizations.
- Follow-up checklist and suggested owner for each item.

8) 08-product-and-agreements.md
- **Preservation (BLOCKING)**: If `08-product-and-agreements.md` already exists and contains content beyond headings/placeholders (DoR/DoD completed by humans), do NOT regenerate it: preserve it intact and omit it from this discovery pass. Only generate the empty template if the file does not exist. If the user explicitly requests regeneration, first create a backup in `.quinoto-spec/discovery/_archived/` and request confirmation before overwriting.
- **Product Vision**: Heading and empty space (or brief placeholder) to describe the purpose.
- **Business Goals/KPIs**: Heading and empty bullet points for the team to complete.
- **Definition of Ready (DoR) / Definition of Done (DoD)**: Section titles only. Do NOT generate predefined checklists. It must remain empty for the team to define their own agreements.
- **Note**: This file is an empty template to be completed by "Humans" (only in initial generation).

At the end of the prompt:
- Specify that each file should be saved exactly in .quinoto-spec/discovery/ with the names indicated above.
- If data is missing that can only be obtained by running the app or reading files, clearly note which commands or permissions are needed to complete the documentation.

**MANDATORY Final Instruction (Changelog):**
Once file generation is complete, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Discovery Executed
- **Summary**: Explored the project and generated specification files in .quinoto-spec/discovery/
