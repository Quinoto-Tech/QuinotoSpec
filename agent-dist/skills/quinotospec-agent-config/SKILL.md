---
name: quinotospec-agent-config
description: 3-layer agent configuration — merge of agent-defaults.toml, agent-team.toml and agent-personal.toml with hot-reload without editing package files.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.agent-config` command delegates here by file.

# Skill: Agent Config

[MASTER INSTRUCTION]
You must help the user customize the personality and behavior of QuinotoSpec agents using the `agent-team.toml` and `agent-personal.toml` layers, without modifying `agent-dist/config/agent-defaults.toml`.

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--agent` `NAME` | No | Configure a specific agent |
| `--team` | No | Write to `.quinoto-spec/agent-team.toml` (versioned) |
| `--personal` | No | Write to `.quinoto-spec/agent-personal.toml` (.gitignored) |
| `--show` | No | Show effective configuration without modifying anything |

**Invocation:**

```bash
@quinotospec.agent-config --show
@quinotospec.agent-config --agent code-reviewer --team
@quinotospec.agent-config --agent doc-writer --personal
```

---

## Step 1 — Show current configuration

```bash
python3 -B agent-dist/skills/quinotospec-agent-config/agent_config.py --root . --list
python3 -B agent-dist/skills/quinotospec-agent-config/agent_config.py --root . --agent {NAME} --json
```

Present to the user:

- Loaded layers (defaults, team, personal).
- Effective personality, principles and communication style.
- Which keys come from each layer (if the user asks).

## Step 2 — Determine the target layer

| Situation | Layer | File |
|-----------|-------|------|
| Team convention (must be versioned) | 2 | `.quinoto-spec/agent-team.toml` |
| Individual preference (not committed) | 3 | `.quinoto-spec/agent-personal.toml` |

If the user does not specify, ask once. Never write to `agent-dist/config/agent-defaults.toml`.

## Step 3 — Write the override

1. Verify that `.quinoto-spec/` exists; if not, suggest `/quinotospec.init`.
2. Create the file with header and only the keys the user requested:

   ```toml
   # .quinoto-spec/agent-team.toml
   [agents.{NAME}]
   principles = ["...", "..."]
   ```

3. If the file already exists, merge preserving previous keys (do not rewrite the whole file).
4. If the layer is personal, ensure `.quinoto-spec/agent-personal.toml` is listed in `.gitignore`.

## Step 4 — Verify the merge

```bash
python3 -B agent-dist/skills/quinotospec-agent-config/agent_config.py --root . --agent {NAME} --json
```

- Confirm that `layers` includes the new layer.
- Confirm that `config` reflects the override.
- If the TOML is invalid, fix it before finishing: an invalid file must not be partially applied.

## Step 5 — Leave a trace

1. If the layer is team-level, register the decision with `/quinotospec.update-changelog`.
2. Remind the user that configuration is reloaded on each activation (hot-reload).

## Rules

- Never modify `agent-dist/config/agent-defaults.toml`.
- Do not commit `agent-personal.toml`.
- Do not apply partial configurations if the TOML fails to parse.
- Describe the observable effect of the override (tone, verbosity, extra principles), not just the TOML.


## When to use

- When joining a project: define the team's tone and rules
- Before `/quinotospec.party-mode` or `/quinotospec.battle-frenzy` to align voices
- When an agent should reinforce a local principle (e.g., "always strict TypeScript")
- To audit what effective configuration an agent has

## Layers

| Layer | File | Versioned | Purpose |
|-------|------|-----------|---------|
| 1. Defaults | `agent-dist/config/agent-defaults.toml` | Yes (package) | Base personality of the 9 agents. **Do not edit.** |
| 2. Team | `.quinoto-spec/agent-team.toml` | Yes | Team conventions |
| 3. Personal | `.quinoto-spec/agent-personal.toml` | No (`.gitignore`) | Local preferences |

Merge: `defaults -> team -> personal`. The last layer that defines a key wins; tables are deep-merged.

Legacy paths supported: `.quinoto-spec/_config/agent-team.toml` and `.quinoto-spec/_config/agent-personal.toml`.

## Invocation

```bash
python3 -B agent-dist/skills/quinotospec-agent-config/agent_config.py --root . --list
python3 -B agent-dist/skills/quinotospec-agent-config/agent_config.py --root . --agent architect
python3 -B agent-dist/skills/quinotospec-agent-config/agent_config.py --root . --agent architect --json
```

## Team override example

```toml
# .quinoto-spec/agent-team.toml
[defaults.all.communication_style]
language = "english"
verbosity = "low"

[agents.code-reviewer]
model_suggestion = "opencode-go/mimo-v2.6-pro"
principles = ["Block any PR without tests", "Every observation must come with evidence"]
```

`model_suggestion` sets the model QuinotoSpec recommends for that persona (verify IDs with `opencode models`). It is advisory: to pin OpenCode's runtime model for the subagent, set `model: <provider>/<model>` in the agent's frontmatter or `agents.<id>.model` (`agent.<id>.model` in OpenCode v1) in `opencode.json`.

## Personal override example

```toml
# .quinoto-spec/agent-personal.toml  (.gitignored)
[agents.doc-writer.communication_style]
verbosity = "high"
```

## `--json` output

```json
{
  "schema_version": 1,
  "agent": "architect",
  "layers": [
    {"layer": "defaults", "path": ".../agent-defaults.toml"},
    {"layer": "team", "path": ".../.quinoto-spec/agent-team.toml"}
  ],
  "config": {"display_name": "Alba", "title": "Systems Architect"}
}
```
