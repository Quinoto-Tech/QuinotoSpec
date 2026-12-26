---
date: {{YYYY-MM-DD}}
service_path: {{SERVICE_PATH}}
service_name: {{SERVICE_NAME}}
s_final: {{S_FINAL}}
classification: "{{CLASSIFICATION}}"
h_total: {{H_TOTAL}}
s_proxy: {{S_PROXY}}
stack: {{STACK_SUMMARY}}
---

# The Tiwaz Rune — Entropy Report

**Service:** {{SERVICE_NAME}} (`{{SERVICE_PATH}}`)
**Date:** {{YYYY-MM-DD}}
**Stack:** {{STACK_SUMMARY}}

---

## Executive Summary

{{EXECUTIVE_SUMMARY}}

**S_final: {{S_FINAL}}** — {{CLASSIFICATION}}

---

## Detected Stack

| Aspect | Value |
|--------|-------|
| Language(s) | {{LANGUAGES}} |
| Framework(s) | {{FRAMEWORKS}} |
| Architectural pattern | {{ARCHITECTURE_PATTERN}} |
| Communication | {{COMMUNICATION_TYPE}} |
| Build / Package | {{BUILD_FILES}} |

---

## Composite Scores

### Formal Score (v2) — H_total: {{H_TOTAL}}

```
H_total = 0.30 * H_graph_norm + 0.20 * H_complexity + 0.15 * H_churn_norm
        + 0.15 * H_config_norm + 0.10 * H_size_norm + 0.10 * H_testing
```

| Dimension | Value | Weight | Contribution |
|-----------|-------|--------|--------------|
| H_graph_norm | {{H_GRAPH}} | 0.30 | {{H_GRAPH_CONTRIB}} |
| H_complexity | {{H_COMPL}} | 0.20 | {{H_COMPL_CONTRIB}} |
| H_churn_norm | {{H_CHURN}} | 0.15 | {{H_CHURN_CONTRIB}} |
| H_config_norm | {{H_CONFIG}} | 0.15 | {{H_CONFIG_CONTRIB}} |
| H_size_norm | {{H_SIZE}} | 0.10 | {{H_SIZE_CONTRIB}} |
| H_testing | {{H_TESTING}} | 0.10 | {{H_TESTING_CONTRIB}} |
| **H_total** | | | **{{H_TOTAL}}** |

### Proxy Score (v1) — S_proxy: {{S_PROXY}}

```
S_proxy = 0.20*S_compl + 0.25*S_coup + 0.10*S_config + 0.15*S_deps
        + 0.15*S_sec + 0.10*S_test + 0.05*S_obs
```

| Dimension | Score | Weight | Contribution |
|-----------|-------|--------|--------------|
| S_complexity | {{S_COMPL}} | 0.20 | {{S_COMPL_CONTRIB}} |
| S_coupling | {{S_ACOP}} | 0.25 | {{S_ACOP_CONTRIB}} |
| S_config | {{S_CONFIG}} | 0.10 | {{S_CONFIG_CONTRIB}} |
| S_dependencies | {{S_DEPS}} | 0.15 | {{S_DEPS_CONTRIB}} |
| S_security | {{S_SEG}} | 0.15 | {{S_SEG_CONTRIB}} |
| S_testing | {{S_TEST}} | 0.10 | {{S_TEST_CONTRIB}} |
| S_observability | {{S_OBS}} | 0.05 | {{S_OBS_CONTRIB}} |
| **S_proxy** | | | **{{S_PROXY}}** |

### Final Score

```
S_final = 0.60 * {{H_TOTAL}} + 0.40 * {{S_PROXY}} = {{S_FINAL}}
```

| Range | Classification |
|-------|----------------|
| 0.00–0.20 | Low entropy |
| 0.21–0.50 | Medium entropy |
| 0.51–0.75 | High entropy |
| 0.76–1.00 | Critical entropy |

---

## PHASE 1 — Formal Metrics

### 1.1 Dependency Graph Entropy

```
H(G) = -Σ (degree(n) / 2|E|) * log2(degree(n) / 2|E|)
H_norm(G) = H(G) / log2(|V|) = {{H_GRAPH}}
```

|V| = {{NUM_NODES}} nodes, |E| = {{NUM_EDGES}} edges

**Simplified graph (ASCII):**

```
{{GRAPH_ASCII}}
```

### 1.2 Cyclomatic Complexity Entropy

```
H(system) = {{H_COMPL_RAW}}
```

### 1.3 Size Distribution Entropy

```
H_size_norm = {{H_SIZE}}
```

**Distribution (ASCII):**

```
{{SIZE_HISTOGRAM_ASCII}}
```

### 1.4 Churn Entropy

```
H_churn_norm = {{H_CHURN}}
```

**Hotspots (>20% commits):**

| File | % Commits | Impact |
|------|-----------|--------|
{{CHURN_HOTSPOTS_TABLE}}

### 1.5 Configuration Entropy

```
H_config_norm = {{H_CONFIG}}
```

---

## PHASE 2 — Findings by Dimension

{{FINDINGS_BY_DIMENSION}}

---

## PHASE 3 — Remediation Plan

### Immediate (this sprint)

{{REMEDIATION_IMMEDIATE}}

### Short term (1–2 sprints)

{{REMEDIATION_SHORT}}

### Medium term (1–2 months)

{{REMEDIATION_MEDIUM}}

---

## PHASE 4 — Tracking Metrics

| # | Metric | Formula | Current Value | Frequency | Target |
|---|--------|---------|---------------|-----------|--------|
{{TRACKING_METRICS_TABLE}}

---

## Baseline Comparison

{{BASELINE_COMPARISON}}
