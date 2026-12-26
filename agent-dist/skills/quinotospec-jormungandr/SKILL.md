---
name: quinotospec-jormungandr
description: The World Serpent — cycle detection in the artifact DAG and import graph. It dies biting its own tail, like your dependencies.
---

# Skill: Quinotospec Jormungandr — The World Serpent

> Jormungandr surrounds Yggdrasil and bites its own tail. If your artifacts do the same, the build drowns.

## When to use

- `validate --strict` must fail if there is a cycle
- Before `schema-fork` with new dependencies
- As a gate for `create-proposal` if it declares cyclic `requires`

## Invocation

```bash
/quinotospec-jormungandr --schema .quinoto-spec/schema.yaml
/quinotospec-jormungandr --check-imports ./services
/quinotospec-jormungandr   # both
```

## Behavior

### 1. Cycles in schema.yaml (DAG)

Reads `artifacts[].id` + `artifacts[].requires` and builds the DAG. Runs Kahn topological sort:

- If sort includes all nodes → `OK: DAG acyclic (N nodes, order: ...)`
- If a node remains unvisited → `CYCLE: a -> b -> c -> a` with the list of cycle edges

Output: exit 1 on cycle, suggests `schema-fork` to break the lowest-priority `requires`.

Implementation: `check.py` uses `yaml` if available, fallback to manual parsing of `id:/requires:` with grep+awk (no dependencies).

### 2. Cycles in imports (optional, --check-imports)

For Node/Python/Rust stacks, parses static imports and detects file cycles (intra-service only). Uses `grep -r "from.*import\|require\|use "` and the same Kahn algorithm. Reports `WARN: potential cycle fileA -> fileB -> fileA (verify at runtime)`.

### 3. Validate integration

`scripts/validate-all.sh` invokes `jormungandr --schema` in `--strict` mode as step 5. Without strict, only warns.

## Rules

- Does not require `pyyaml` — fallback to grep
- Only BLOCKING on schema DAG; imports is WARNING (false positives due to dynamic imports)
