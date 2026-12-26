---
name: quinotospec-extension-manager
description: Manage extensions and local presets with versioned manifest, auditable registry, transactional installation, and explicit hooks.
---

# Extension Manager

Manage the lifecycle of extensions and presets without executing remote code or resolving conflicts silently.

## Model

- Extensions: `.quinoto-spec/extensions/<id>/extension.yml`.
- Presets: `.quinoto-spec/presets/<id>/preset.yml`.
- Auditable registry: `.quinoto-spec/extensions/.registry`.
- Local catalogs: `extensions/catalog.json` and `extensions/catalog.community.json`.
- Template resolution: `quinotospec-template-resolver` applies overrides → presets → extensions → core.

## Commands

```bash
python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . --json search jira

python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . install --kind extension --source ./my-extension

python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . update --kind extension --source ./my-extension

python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . --json list

python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . info --kind extension my-extension

python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . remove --kind extension my-extension --yes
```

`install` and `update` validate the manifest before copying, reject symlinks, and write the registry atomically. `remove` requires `--yes` and only removes registered paths.

## Hooks

Hooks are declared in `extension.yml` under the 17 points of the contract. Listing them is read-only:

```bash
python3 agent-dist/skills/quinotospec-extension-manager/extension_manager.py \
  --root . --json hooks --point before_apply
```

Running automatic hooks requires `--run --yes`; manual hooks are only reported. Commands run without `shell`, with timeout and visible exit code.

## Security

- Do not install HTTP sources by default; the catalog must provide a verifiable local path.
- Do not modify the core to register an extension.
- Do not run `auto` hooks during `install` or `update`; doing so requires an explicit invocation.
- Reject unsafe IDs, paths, manifests, and source files.
- Register the change with `quinotospec-update-changelog` after installing, updating, or removing.

## Integration

- `@quinotospec.extension-install` installs a local or catalog extension.
- `@quinotospec.preset-install` installs a local or catalog preset.
- Core workflows consult `hooks` at their before/after points and only run automatic hooks with confirmation.
- `@quinotospec.update-agents` includes active extensions in the generated `AGENTS.md`.
