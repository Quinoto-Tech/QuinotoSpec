---
name: quinotospec-extension-install
description: Install a local or catalog extension with manifest validation, staging, and auditable registry.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.extension-install` command delegates here by file.

# Skill: Extension Install

Install an extension without modifying the core and without automatically running hooks.

## Parameters

- `SOURCE`: local path or `catalog:<id>`.
- `CATALOG`: optional catalog when `SOURCE` uses `catalog:`.
- `REPLACE`: only for explicit reinstallation; prefer `@quinotospec.extension-update`.

## Steps

1. Verify that `SOURCE` is a local directory without symlinks.
2. Validate `extension.yml`: schema, ID, version, `provides`, requirements, and hooks.
3. Run:

```bash
python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . install --kind extension --source {{SOURCE}} --catalog {{CATALOG}}
```

4. Verify `.quinoto-spec/extensions/.registry` and the winning layer with `template_resolver.py`.
5. Present installed commands, skills, templates, and hooks; do not run `auto` hooks without explicit confirmation.
6. If the project has `config.yaml`, add the extension to `extensions.active` only with confirmation.
7. Register the change with `quinotospec-update-changelog`.

## Errors

- Missing, invalid manifest with unsafe path or symlink: stop without modifying the target.
- Remote source: stop; this version only installs verifiable local paths.
- ID already installed: use update or explicit `--replace`.


## When to use

- When a project needs optional capabilities (checkers, hooks, extra skills) without modifying the package core
- Explicit reinstallation with `--replace` (prefer `@quinotospec.extension-update`)

## Execution Steps

1. Verify that `SOURCE` is a local directory without symlinks.
2. Validate `extension.yml`: schema, ID, version, `provides`, requirements, and hooks.
3. Run:

```bash
python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . install --kind extension --source {{SOURCE}} --catalog {{CATALOG}}
```

4. Verify `.quinoto-spec/extensions/.registry` and the winning layer with `template_resolver.py`.
5. Present installed commands, skills, templates, and hooks; do not run `auto` hooks without explicit confirmation.
6. If the project has `config.yaml`, add the extension to `extensions.active` only with confirmation.
7. Register the change with `quinotospec-update-changelog`.

## Error Handling

- Missing, invalid manifest with unsafe path or symlink: stop without modifying the target.
- Remote source: stop; this version only installs verifiable local paths.
- ID already installed: use update or explicit `--replace`.
