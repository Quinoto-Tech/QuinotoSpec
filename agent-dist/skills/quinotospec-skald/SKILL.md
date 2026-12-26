---
name: quinotospec-skald
description: The Court Poet — living docs without duplication. Unifies onboard-* and bilingual README sync from a single source.
---

# Skill: Quinotospec Skald — The Court Poet

> The Skald keeps the sagas so they aren't lost. One source, many voices.

## Problem it solves

- 5 `onboard-developer/product/support/general/simple` skills duplicate 80% of logic — 5x maintenance
- `README.md` (770 lines) and `README_EN.md` (741) 95% duplicated without sync — drift on every bump
- `docs/ARCHITECTURE.md` repeats counts that Norns already synchronizes

## Invocation

```bash
/quinotospec-skald --role developer   # was: onboard-developer
/quinotospec-skald --role product     # was: onboard-product
/quinotospec-skald --role support
/quinotospec-skald --role general
/quinotospec-skald --role simple
/quinotospec-skald --sync-readme      # regenerates README_EN from source README.md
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

### 2. README sync (single source)

Source: `README.md` (ES) — `README_EN.md` is generated via:

```
README.md (source) --Skald--> README_EN.md (derived)
```

Skald doesn't translate with LLM (avoids hallucination); it only synchronizes **structure, tables, counts, badges, workflows list** and marks `<!-- EN:needs-translation -->` blocks where the human should translate. Norns already syncs badges, Skald syncs workflows/skills/rules tables.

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

- Single source: never edit `README_EN.md` directly — edit `README.md` and run `--sync-readme`
- Legacy shims aren't deleted (compatibility) but their SKILL.md should say "DEPRECATED: use quinotospec-skald"
