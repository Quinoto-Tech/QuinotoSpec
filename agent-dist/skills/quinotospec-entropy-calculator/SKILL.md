---
name: quinotospec-entropy-calculator
description: Calculates formal entropy metrics (Shannon v2) and technical debt proxies (v1) for The Tiwaz Rune workflow.
---

# Skill: Quinotospec Entropy Calculator

Calculation engine for `@quinotospec.tiwaz-rune`. Provides formulas, stack-specific heuristics and commands to obtain reproducible numeric values.

**Input:** `SERVICE_PATH` (default: `.`)

---

## Section: formal-metrics

### Dependency graph — H(G)

1. Identify modules/layers based on directory structure and stack conventions.
2. For each source file, extract imports by language:

| Stack | Command / Pattern |
|-------|-------------------|
| TypeScript/JS | `rg "^import .* from" --glob "*.{ts,tsx,js,jsx}"` |
| Python | `rg "^(from|import) " --glob "*.py"` |
| Go | `rg "^import" --glob "*.go"` |
| Java | `rg "^import " --glob "*.java"` |
| Rust | `rg "^use " --glob "*.rs"` |

3. Group files into nodes (layer or first-level package).
4. Build directed edges between nodes.
5. Calculate degree(n) = in-degree + out-degree per node.
6. Apply Shannon formula and normalize.

**ASCII graph** (mandatory in output):

```
[domain] ──→ [application] ──→ [infrastructure]
     ↑              │
     └──────────────┘  ⚠️ cycle detected
```

### Cyclomatic complexity — H(system)

Heuristic per function/method (without external tool):
- CC ≈ 1 + number of decision points (`if`, `else if`, `for`, `while`, `case`, `catch`, `&&`, `||`, `?`)
- `H(f) = log2(CC)` (minimum log2(1) = 0 for branchless functions)
- Weight by file lines for H(system)

If the stack has a static analysis tool, prefer it:
- JS/TS: `npx eslint --rule 'complexity: [error, 10]'` or similar
- Python: `radon cc -a -s`
- Go: `gocyclo`

### Size distribution — H_size

```bash
# Count lines per source file (exclude node_modules, vendor, dist, .git)
find SERVICE_PATH -type f \( -name "*.ts" -o -name "*.py" -o -name "*.go" -o -name "*.java" -o -name "*.rs" \) \
  -not -path "*/node_modules/*" -not -path "*/vendor/*" -not -path "*/dist/*" \
  -exec wc -l {} + | sort -n
```

Calculate H_size and H_size_norm. Generate ASCII histogram:

```
Lines  │ Frequency
  0-50 │ ████████████ (24)
51-100 │ ██████ (12)
101-300│ ████ (8)
  >300 │ ██ (3)  ⚠️
```

### Churn — H_churn

```bash
git -C SERVICE_PATH log --since="6 months ago" --name-only --pretty=format: \
  | sort | uniq -c | sort -rn | head -20
```

- Calculate H_churn over all files with commits.
- Mark hotspots: files with >20% of total commits.

### Configuration — H_config

1. List config files: `application*.yml`, `.env*`, `config/*`, `settings*.py`, etc.
2. Extract keys from each profile/environment.
3. Count keys that vary between profiles.
4. Calculate H_config.

### H_testing

```
H_testing = 1 - (test_files / source_files)
```

Count files in `*test*`, `*spec*`, `__tests__/`, `tests/` vs source files.

---

## Section: proxy-metrics

### 2.1 Complexity (S_complexity)

| Signal | Threshold | Partial score |
|--------|-----------|---------------|
| Files >300 lines | per file | +0.1 each (max 1.0) |
| Functions CC > 10 | per function | +0.05 each (max 1.0) |
| Duplication ratio | >5% LOC | +0.3 |

### 2.2 Coupling (S_coupling)

| Signal | Score |
|--------|-------|
| Layer violation (domain → infrastructure inverted) | +0.2 each |
| Circular dependency detected | +0.4 |
| Fan-out > 10 in a module | +0.2 |

Detect cycles with DFS on the formal step graph.

### 2.3 Configuration (S_config)

| Signal | Score |
|--------|-------|
| Secrets in source code (not .env) | +0.5 |
| >3 config files per environment | +0.2 |
| Keys without documented default | +0.1 |

### 2.4 Dependencies (S_dependencies)

Analyze stack manifest (`package.json`, `go.mod`, `requirements.txt`, etc.):
- Total > 50 direct dependencies → +0.2
- No lockfile → +0.3
- Dependencies with version `*` or unpinned → +0.2

### 2.5 Security (S_security)

Review against `06-devops-ci-security.md` if it exists:
- Stack traces to client → +0.3
- Inputs without validation on public endpoints → +0.3
- No CORS/auth filters on sensitive routes → +0.2

### 2.6 Testing (S_testing)

```
S_testing = 1 - min(test_source_ratio, 1.0)
```

Layers without any test → +0.2 additional per layer.

### 2.7 Observability (S_observability)

| Signal present | Reduces score |
|----------------|---------------|
| Structured logging (JSON/logger with levels) | -0.2 |
| Metrics/tracing (Prometheus, OpenTelemetry, etc.) | -0.2 |
| Health check endpoint | -0.1 |
| Circuit breaker / retry configured | -0.1 |

Base score 1.0, subtract found signals (minimum 0).

---

## Proxy score normalization

All S_* must be normalized to range [0, 1] before calculating S_proxy.

---

## Structured output (--json)

When the workflow requests `--json`, return in addition to the Markdown report:

```json
{
  "service_path": ".",
  "formal": {
    "h_graph_norm": 0.72,
    "h_complexity": 3.1,
    "h_churn_norm": 0.45,
    "h_config_norm": 0.60,
    "h_size_norm": 0.82,
    "h_testing": 0.35,
    "h_total": 0.58
  },
  "proxy": {
    "s_complexity": 0.45,
    "s_coupling": 0.55,
    "s_config": 0.20,
    "s_dependencies": 0.30,
    "s_security": 0.25,
    "s_testing": 0.60,
    "s_observability": 0.40,
    "s_proxy": 0.42
  },
  "s_final": 0.52,
  "classification": "High entropy",
  "hotspots": [
    { "file": "src/services/order.service.ts", "lines": 847, "impact": "HIGH" }
  ]
}
```
