---
name: quinotospec-update-agents
description: Dynamically generates AGENTS.md from config.yaml, active inventory, extensions and discovery context.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.update-agents` command delegates here by file.

# Skill: Update Agents

Keeps the project reference file aligned with its actual configuration.

## Steps

1. Verify `.quinoto-spec/config.yaml`; if missing, create one from `config-template.yml` and request completing the stack values.
2. Read the registry `.quinoto-spec/extensions/.registry` and the workflows/skills/rules inventory.
3. Run:

```bash
python3 agent-dist/skills/quinotospec-update-agents/update_agents.py \
  --root . --config .quinoto-spec/config.yaml --write
```

4. Verify the result:

```bash
python3 agent-dist/skills/quinotospec-update-agents/update_agents.py \
  --root . --config .quinoto-spec/config.yaml --check --json
```

5. Do not edit `AGENTS.md` manually; record the regeneration with `quinotospec-update-changelog`.

## Errors

- Unresolved placeholder: fix `config.yaml` and re-run.
- Missing or invalid config: do not generate a partial file.
- Change in inventory/extensions: re-run the command.


## Sources

1. `.quinoto-spec/config.yaml`.
2. Available workflows and skills in the inventory.
3. `.quinoto-spec/extensions/.registry`.
4. Discovery context, when available.
5. `agent-dist/templates/AGENTS-template.md`.

## Usage

```bash
python3 agent-dist/skills/quinotospec-update-agents/update_agents.py \
  --root . --config .quinoto-spec/config.yaml --write

python3 agent-dist/skills/quinotospec-update-agents/update_agents.py \
  --root . --config .quinoto-spec/config.yaml --check --json
```

Use `--inventory-root` when the inventory is at a different root and `--state-root` to read extensions from the target project. The generator writes atomically, preserves the file if unchanged and fails on unresolved placeholders.

## Rules

- Do not edit the generated `AGENTS.md` manually.
- `config.yaml` is the project source; the template only defines structure.
- Extensions are included from the registry, not from arbitrary paths.
- Regenerate after init, stack changes, activating workflows or installing/removing extensions.
- Verify with `--check` before closing a task.
