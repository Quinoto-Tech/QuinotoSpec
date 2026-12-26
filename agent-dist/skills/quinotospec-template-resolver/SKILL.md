---
name: quinotospec-template-resolver
description: Resolves templates, commands and skills through overrides, presets, extensions and core in priority order.
---

# Template Resolver

Resolves a name against four layers and returns the first regular candidate found:

1. `.quinoto-spec/overrides/`
2. `.quinoto-spec/presets/` sorted by ascending priority
3. `.quinoto-spec/extensions/` sorted by ascending priority
4. `agent-dist/` from core

## Usage

```bash
python3 agent-dist/skills/quinotospec-template-resolver/template_resolver.py \
  --root . --kind template --name proposal-template.md --json

python3 agent-dist/skills/quinotospec-template-resolver/template_resolver.py \
  --root . --kind command --name quinotospec.apply.md

python3 agent-dist/skills/quinotospec-template-resolver/template_resolver.py \
  --root . --kind skill --name quinotospec-tdd --json
```

## Contract

- `template` searches `templates/`.
- `command` searches `commands/` and `workflows/`.
- `skill` searches `skills/<name>/SKILL.md` and `skills/<name>.md`.
- Presets and extensions are sorted by `priority`; a lower number has higher priority.
- Symlink candidates are rejected.
- Output indicates `layer`, `path` and all reviewed candidates.
- The resolver is read-only and does not load code from an extension.

## Integration

Consumers should use the resolver instead of opening `agent-dist/templates/` directly. An extension can add a template without modifying core; a project override still has the highest priority.
