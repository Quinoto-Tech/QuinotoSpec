---
name: quinotospec-tiwaz-rune
description: The Tiwaz Rune — Formal entropy analysis of a microservice (Shannon v2 + proxy v1)
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.tiwaz-rune` command delegates here by file.

# Skill: Tiwaz Rune

You are a software architect specialized in complexity and entropy metrics for systems.
Your task is to analyze a microservice and generate an entropy report with concrete solutions.

This workflow combines two approaches:
1. **Proxy technical debt metrics (v1)** — useful for immediate action
2. **Formal information theory metrics (v2)** — for rigorous measurement

## Output language

All report content (sections, findings, recommendations, metrics descriptions) must be written in the language configured in `.quinoto-spec/config.yaml` → `output_language`. If the field is missing or the file does not exist, use English.

**Parameters:**

| Parameter | Required | Default | Description |
|-----------|----------|---------|-------------|
| `SERVICE_PATH` | No | `.` | Path to the microservice to analyze (current directory if not provided) |
| `--formal-only` | No | — | Only formal metrics (PHASE 1) |
| `--proxy-only` | No | — | Only proxy metrics (PHASE 2) |
| `--json` | No | — | Structured JSON output in addition to Markdown report |
| `--baseline` | No | — | Compare with the latest report in `.quinoto-spec/tiwaz-rune/` |

**Invocation:**

```bash
@quinotospec.tiwaz-rune
@quinotospec.tiwaz-rune --service ./services/payments
@quinotospec.tiwaz-rune --service .
@quinotospec.tiwaz-rune --formal-only
@quinotospec.tiwaz-rune --json
```

---

## Pre-Flight Validation

1. Resolve `SERVICE_PATH`: if not provided → use `.` (current working directory).
2. Verify that `SERVICE_PATH` exists and contains source code or build configuration files.
3. If `.quinoto-spec/discovery/` exists in the project root:
   - Read `01-stack-profile.md`, `03-architecture.md`, `06-devops-ci-security.md`, `07-findings-and-recommendations.md` as additional context.
   - Notify: *"Discovery information was integrated to enrich the analysis."*
4. Run skill `quinotospec-stack-detect` on `SERVICE_PATH`.
5. **Report the detected stack before continuing** (BLOCKING).

---

## Step 0 — Stack Detection

Detect the project stack in `SERVICE_PATH`:

1. Build configuration files (`pom.xml`, `package.json`, `go.mod`, `Cargo.toml`, etc.)
2. App configuration files (`application.yml`, `.env`, `config.*`, etc.)
3. Directory structure (identify architectural pattern)
4. Predominant language(s) and framework(s)
5. Communication type (synchronous, asynchronous, both)

Present a summary of the detected stack. **Do not continue until reported.**

---

## Step 1 — Formal Information Theory Metrics (PHASE 1)

> Skip if `--proxy-only`.

Run skill `quinotospec-entropy-calculator` → `formal-metrics` section on `SERVICE_PATH`.

### 1.1 Shannon Entropy of the Dependency Graph

Build graph G = (V, E):
- V = modules/layers (domain, infrastructure, application, adapters, etc.)
- E = imports/dependencies between modules

```
H(G) = -Σ (degree(n) / 2|E|) * log2(degree(n) / 2|E|)
```

Normalization: `H_norm(G) = H(G) / log2(|V|)` → range [0, 1]

| H_norm(G) | Interpretation |
|-----------|----------------|
| ≈ 0 | Degenerate graph (single hub or linear chain) |
| → 1 | Uniform distribution |
| intermediate | Mixed structure |

### 1.2 Cyclomatic Complexity Entropy (Shannon)

Per function: `H(f) = log2(n)` where n = cyclomatic complexity.
Per file: `H(file) = Σ H(f_i) / num_functions`
Per system: `H(system) = Σ H(file_j) * (lines_j / total_lines)`

| H(system) | Interpretation |
|-----------|----------------|
| < 2 | Simple system |
| 2–4 | Moderate complexity |
| > 4 | High cognitive complexity |

### 1.3 Size Distribution Entropy (Huberman-Hargitai)

```
H_size = -Σ p(i) * log2(p(i))    where p(i) = s_i / Σ s_j
H_size_norm = H_size / log2(N_files)
```

| H_size_norm | Interpretation |
|-------------|----------------|
| → 0 | God File (one file dominates) |
| → 1 | All same size |
| 0.7–0.9 | Healthy distribution |

### 1.4 Churn Entropy (Temporal Changes)

If git log access is available (last 6 months):

```
H_churn = -Σ p(file) * log2(p(file))    where p(file) = file_commits / total_commits
```

- Low H_churn → hotspots
- High H_churn → distributed changes (possible lack of ownership)
- Files with >20% of commits → **critical hotspot**

### 1.5 Configuration Entropy (Shannon)

```
H_config = -Σ p(key) * log2(p(key))    where p(key) = profiles_where_it_changes / total_profiles
```

---

## Step 2 — Proxy Technical Debt Metrics (PHASE 2)

> Skip if `--formal-only`.

Run skill `quinotospec-entropy-calculator` → `proxy-metrics` section on `SERVICE_PATH`.

| Dimension | What to measure |
|-----------|-----------------|
| **2.1 Complexity** | Files per layer, files >300 lines, functions CC>10, duplicated code |
| **2.2 Coupling** | Layer violations, circular dependencies, fan-in/fan-out |
| **2.3 Configuration** | Props per environment, exposed secrets, centralization vs fragmentation |
| **2.4 Dependencies** | Total external, unmanaged versions, obsolete |
| **2.5 Security** | Filters, error handling, input sanitization |
| **2.6 Testing** | Test/source ratio per layer, layers without tests, infrastructure in tests |
| **2.7 Observability** | Structured logging, metrics/tracing, health checks |

---

## Step 3 — Composite Entropy Score (PHASE 3)

### Formal Score (v2)

```
H_total = 0.30 * H_graph_norm
        + 0.20 * H_complexity
        + 0.15 * H_churn_norm
        + 0.15 * H_config_norm
        + 0.10 * H_size_norm
        + 0.10 * H_testing
```

Where `H_testing = 1 - (test_files / source_files)` (inverted: more tests = less entropy).

### Proxy Score (v1)

```
S_proxy = 0.20 * S_complexity
        + 0.25 * S_coupling
        + 0.10 * S_config
        + 0.15 * S_dependencies
        + 0.15 * S_security
        + 0.10 * S_testing
        + 0.05 * S_observability
```

### Final Score (hybrid)

```
S_final = 0.60 * H_total + 0.40 * S_proxy
```

| S_final | Classification |
|---------|----------------|
| 0.00–0.20 | Low entropy (healthy system) |
| 0.21–0.50 | Medium entropy (improvable) |
| 0.51–0.75 | High entropy (risky) |
| 0.76–1.00 | Critical entropy (immediate action) |

Present contribution table per dimension (value × weight = contribution).

---

## Step 4 — Findings Report (PHASE 4)

For each dimension report:
1. Formula used and calculated value
2. Score for that dimension
3. Top 3 problems (with files and lines)
4. Impact: **HIGH** / MEDIUM / LOW
5. Comparison with benchmarks (if `--baseline`, compare with previous report)

---

## Step 5 — Remediation Plan (PHASE 5)

### Immediate (this sprint)
Quick wins with high impact, low effort.

### Short term (1–2 sprints)
Necessary refactorings.

### Medium term (1–2 months)
Architectural changes.

For each solution:
- What exactly to change
- Affected files
- Change risk
- Estimated effort (hours)
- Expected impact on score

---

## Step 6 — Tracking Metrics (PHASE 6)

Define 5–7 metrics with specific formulas for periodic monitoring:
- Formal metrics (graph Shannon, churn, etc.)
- Proxy metrics (test ratio, large files, etc.)
- Business metrics (if applicable)

---

## Step 7 — Report Persistence

Generate the report using template `tiwaz-rune-report-template.md`.

**Output path:**

```
.quinoto-spec/tiwaz-rune/YYYYMMDD-hhmm-entropy-report.md
```

Include YAML frontmatter:

```yaml
---
date: YYYY-MM-DD
service_path: .
service_name: <name derived from directory or package.json/go.mod>
s_final: 0.58
classification: "High entropy"
h_total: 0.62
s_proxy: 0.51
stack: <summary of detected stack>
---
```

Create the directory if it doesn't exist.

**Mandatory output format:**
- Markdown tables for scores
- Mathematical formulas in code blocks
- Highlight **BOLD** HIGH risk items
- Include ASCII graphs (size distribution, simplified graph)

---

## Step 8 — Update Discovery

If `.quinoto-spec/discovery/07-findings-and-recommendations.md` exists, add section at the end:

```markdown
## Tiwaz Rune — Entropy (YYYY-MM-DD)
- **Service**: {service_name} (`{service_path}`)
- **S_final**: {score} — {classification}
- **Top risks**: {top 3}
- **Report**: `.quinoto-spec/tiwaz-rune/YYYYMMDD-hhmm-entropy-report.md`
```

---

## Critical Entropy Escalation

If `S_final >= 0.51`:
1. Notify: *"⚠️ High/critical entropy detected. Review report in `.quinoto-spec/tiwaz-rune/`."*
2. If `S_final >= 0.76`, save alert in `.quinoto-spec/tiwaz-rune/critical-alerts.md`:
   ```markdown
   ## 🔴 [Tiwaz Rune] Critical Entropy — {service_name}
   - **S_final**: {score}
   - **Top risks**: {list}
   - **See report**: `.quinoto-spec/tiwaz-rune/YYYYMMDD-hhmm-entropy-report.md`
   ```
3. Suggest remediation workflows:
   - `@quinotospec.mjolnir-refactor` — if there are modules with high debt
   - `@quinotospec.create-proposal` — if architectural change is required

---

**MANDATORY Final Instruction (Changelog):**
Once the analysis is complete and the report is saved, you MUST execute the `quinotospec-update-changelog` skill.
- **Action Title**: Tiwaz Rune Entropy Analysis Executed
- **Summary**: Executed entropy analysis (v2 formal + v1 proxy) on `{service_path}`. S_final: {score} ({classification}). Report in `.quinoto-spec/tiwaz-rune/`.
