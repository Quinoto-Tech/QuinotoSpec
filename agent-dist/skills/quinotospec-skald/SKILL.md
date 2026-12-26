---
name: quinotospec-skald
description: The Court Poet — living docs without duplication. Unifies onboard-* skills and README badge sync.
---

# Skill: Quinotospec Skald — The Court Poet

> The Skald keeps the sagas so they aren't lost. One source, many voices.

## Problem it solves

- 5 `onboard-developer/product/support/general/simple` skills duplicate 80% of logic — 5x maintenance
- `README.md` badges and counts drift from `.version` and `agent-dist/` actual counts
- `docs/ARCHITECTURE.md` repeats counts that Norns already synchronizes

## Invocation

```bash
/quinotospec-skald --role developer   # was: onboard-developer
/quinotospec-skald --role product     # was: onboard-product
/quinotospec-skald --role support
/quinotospec-skald --role general
/quinotospec-skald --role simple
/quinotospec-skald --sync-readme      # syncs README.md badges from .version and agent-dist/
```

Valid roles: `developer | product | support | general | simple` — maps to the 5 legacy skills (now wrappers that delegate to Skald).

## Behavior

### 1. Unified onboard

Skald reads `discovery/8 files + specs/ + schema.yaml` and generates `.quinoto-spec/onboard/<role>.md` with sections:

| Role | Focus |
|------|-------|
| developer | setup, architecture, endpoints, debt, tests |
| product | vision, roadmap, DoR/DoD, metrics |
| support | observable endpoints, failure points, runbooks |
| general | balanced |
| simple | jargon-free language, analogies |

Single template with conditional blocks `{{#role=developer}}...{{/role}}` — not 5 templates. Currently lives inline in this `SKILL.md` (Structure section); if promoted to a central template it will go in `agent-dist/templates/skald-template.md` (future location, DO NOT reference it until it exists).

Compatibility: the 5 legacy `quinotospec-onboard-*` skills are now shims that invoke `quinotospec-skald --role X` (1 line).

### 2. README sync (badge synchronization)

Source: `README.md` — badges are synchronized from `.version` and `agent-dist/` actual counts via:

```
.version + agent-dist/ --Skald--> README.md badges
```

Skald doesn't translate with LLM (avoids hallucination); it only synchronizes **badges** (version, workflows, skills, rules) from the actual filesystem counts. Norns already syncs version numbers, Skald syncs the counts.

Usage:

```bash
bash agent-dist/skills/quinotospec-skald/sync-readme.sh --check   # only reports drift
bash agent-dist/skills/quinotospec-skald/sync-readme.sh           # applies sync
```

## Structure

```
agent-dist/skills/quinotospec-skald/
├── SKILL.md
└── sync-readme.sh
```

## Rules

- Single source: badges in README.md must match `.version` and `agent-dist/` actual counts
- Legacy shims aren't deleted (compatibility) but their SKILL.md should say "DEPRECATED: use quinotospec-skald"
