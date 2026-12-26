---
name: quinotospec-preset-install
description: Installs a local or catalog preset with explicit priority and template resolution.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.preset-install` command delegates here by file.

# Skill: Preset Install

Installs a preset under `.quinoto-spec/presets/<id>/` and validates that its templates respect the resolution stack.

## Steps

1. Validates `preset.yml`, ID, version, priority, and paths.
2. Executes:

```bash
python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . install --kind preset --source {{SOURCE}} --catalog {{CATALOG}}
```

3. Verifies the registration and uses `template_resolver.py` to check which layer wins for each template.
4. If project overrides exist, don't overwrite them; the preset sits below overrides.
5. Register the change with `quinotospec-update-changelog`.

## Errors

- Invalid priority, unsafe manifest, or symlink: stop.
- ID conflict: use update or confirm `--replace`.
- Don't execute hooks automatically during installation.


## When to use

- When a project wants to adopt a preconfigured package of templates/conventions for a domain (e.g., stack presets)
- After installing an extension, to activate its templates with the correct priority

## Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `SOURCE` | Yes | Local path or `catalog:<id>` |
| `CATALOG` | No | Catalog when `SOURCE` uses `catalog:` |

## Execution Steps

1. Validate `preset.yml`: ID, version, priority, and paths.
2. Execute:

```bash
python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . install --kind preset --source {{SOURCE}} --catalog {{CATALOG}}
```

3. Verify the registration and use `template_resolver.py` to check which layer wins for each template.
4. If project overrides exist, don't overwrite them; the preset sits below overrides.
5. Register the change with `quinotospec-update-changelog`.

## Error Handling

- Invalid priority, unsafe manifest, or symlink: stop.
- ID conflict: use update or confirm `--replace`.
- Don't execute hooks automatically during installation.

## Resolution order

Layer priority order: `overrides -> presets -> extensions -> core`. The preset never wins over project overrides.
