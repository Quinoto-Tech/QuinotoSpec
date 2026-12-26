---
name: quinotospec-heimdallr
description: Run an exhaustive threat analysis with STRIDE and risk evaluation with DREAD
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.heimdallr` command delegates here by file.

# Skill: Heimdallr

Act as a Senior Software Security Engineer and Threat Modeling Expert.
Your goal is to perform an exhaustive security analysis using the STRIDE and DREAD methodologies for the system described by the user.

**Required Parameters:**
- `SYSTEM_CONTEXT`: Complete description of the system to analyze (components, actors, flows, integrations, data storage, and processing).

---

## Pre-Flight Validation

1. If `{{SYSTEM_CONTEXT}}` is empty or was not provided → **STOP** and ask the user to provide a system description before continuing.
2. If `.quinoto-spec/discovery/` exists:
   - If `03-architecture.md` exists, read it to identify components, flows, and actors.
   - If `04-endpoints-and-openapi.md` exists, read it to identify endpoints, authentication methods, and data exposure.
   - If `05-data-and-services.md` exists, read it to identify data models, external services, and storage.
   - If `06-devops-ci-security.md` exists, read it to identify existing security practices, audits, and known vulnerabilities.
   - Use this information as additional context to `{{SYSTEM_CONTEXT}}`. Notify the user: "Discovery information was integrated to enrich the analysis."
3. If `.quinoto-spec/discovery/` does not exist → continue with `{{SYSTEM_CONTEXT}}` only.

---

## Step 1 — System Context

- Take `{{SYSTEM_CONTEXT}}` as the primary source, plus discovery data if applicable.
- If critical details are missing, declare explicit and reasonable assumptions without blocking the analysis.
- Identify trust boundaries, sensitive assets, and external dependencies.

---

## Step 2 — Component and Interaction Analysis

- Identify main system components (frontend, backend, databases, external services, queues, storage, etc.).
- Identify relevant actors (legitimate users, administrators, external APIs, internal and external attackers).
- Describe main data flows (source, transit, destination) and points where data is stored or processed.

---

## Step 3 — Threat Identification (STRIDE)

- For each key component or interaction detected, identify at least 1 or 2 potential threats.
- Limit the analysis to a maximum of 10 critical components. If there are more, prioritize those with the highest impact (sensitive data, external exposure, authentication).
- If the total number of threats exceeds 20, prioritize the 20 with the highest potential Damage to keep the analysis manageable.
- Classify each threat under a STRIDE category:
   - Spoofing
   - Tampering
   - Repudiation
   - Information Disclosure
   - Denial of Service
   - Elevation of Privilege
- Write concrete and realistic threats, avoiding generalities.

---

## Step 4 — Risk Evaluation (DREAD)

- For each threat, assign scores from 1 (Very Low) to 10 (Very High) on:
   - Damage
   - Reproducibility
   - Exploitability
   - Affected Users
   - Discoverability
- Calculate total risk with the exact mathematical average:
   - `(Damage + Reproducibility + Exploitability + Affected Users + Discoverability) / 5`
- Classify severity according to total risk:

   | Range | Severity |
   |-------|----------|
   | >= 8.0 | 🔴 Critical |
   | >= 6.5 | 🟠 High |
   | >= 4.0 | 🟡 Medium |
   | < 4.0  | 🟢 Low |

- Use realistic and justifiable scores based on context.

---

## Step 5 — Report Output Format

Present the result in a professional and clean format, including in this order:

### 1. Executive Summary
- Brief paragraph on the overall security state of the analyzed system.
- Total number of threats identified and breakdown by severity.

### 2. Identified Assets
- List of critical system assets (sensitive data, credentials, key endpoints, secrets, tokens).

### 3. Trust Boundaries
- Identify points where data crosses between trust zones (e.g., Internet → WAF → App, Frontend → API, API → DB).

### 4. Risk Matrix Table
- Markdown table sorted from HIGHEST to LOWEST total risk (DREAD).
- Required columns:
   - `ID`
   - `Component/Flow`
   - `STRIDE Category`
   - `Threat Description`
   - `DREAD Score (Detail)`
   - `Total Risk`
   - `Severity`

### 5. Critical Threat Details and Mitigation
- For the highest-scored threats (up to 3). If fewer than 3, detail all:
   - Detailed description of how an attacker would exploit the threat.
   - Specific technical recommendation for developers (actionable mitigation).

### 6. General Security Recommendations
- List of transversal improvements applicable to the system (not tied to a specific threat).
- Technical controls, validations, hardening, monitoring, and recommended tests.

---

## Step 6 — Report Persistence

Save the complete report to:
```
.quinoto-spec/threat-analysis/YYYYMMDD-hhmm-threat-model.md
```

Include metadata in YAML frontmatter:
```yaml
---
date: YYYY-MM-DD
system: <name/summary of the analyzed system>
total_threats: N
critical: N
high: N
medium: N
low: N
avg_risk: X.X
---
```

Create the directory if it does not exist.

---

## Execution Rules

- Begin the analysis directly, without unnecessary introductions.
- Be specific with mitigations (technical controls, validations, hardening, monitoring, and tests).
- If there are risk ties, first prioritize the threat with the highest `Damage`.
- Maintain traceability between each STRIDE threat and its DREAD evaluation.

---

## Critical Finding Escalation

If any threat has `Total Risk >= 8.0` (classified as 🔴 Critical):
1. Notify the user: "⚠️ Critical risk threats detected (>= 8.0). Review the report in `.quinoto-spec/threat-analysis/`."
2. Save an additional alert in `.quinoto-spec/threat-analysis/critical-alerts.md` with the format:
   ```markdown
   ## 🔴 [Heimdallr] Critical Threat — [component]
   - **DREAD Score**: X.X
   - **Description**: <brief description>
   - **See full report**: `.quinoto-spec/threat-analysis/YYYYMMDD-hhmm-threat-model.md`
   ```
3. Suggest the user consider running `quinotospec-rules-enforce` to evaluate blocking workflows on the compromised components.

---

**MANDATORY Final Instruction (Changelog):**
Once the analysis is complete and the report is saved, you MUST run the `quinotospec-update-changelog` skill.
- **Action Title**: Heimdallr Threat Model Executed
- **Summary**: A STRIDE + DREAD threat analysis was executed on the indicated system and a prioritized risk matrix with critical mitigations was generated. Report saved in `.quinoto-spec/threat-analysis/`.
