---
date: 2026-12-29
prefix: ZZZZ
slug: update-opencode-model-suggestions
format: v2
type: change
---

## [2026-12-29] - Update OpenCode model suggestions for agents and docs

### Summary
- Replaced retired OpenCode model IDs across agents, skills and docs with models verified against live `opencode models` output (14 distinct model IDs verified).
- Assigned role-specific `model_suggestion` values to the 9 built-in personas in `agent-dist/agents/*.md` and mirrored them in `agent-dist/config/agent-defaults.toml` (`architect` → `opencode-go/glm-5.4`, `code-reviewer` → `opencode-go/mimo-v2.6-pro`, `debugger` → `opencode-go/deepseek-v4-pro`, `devops-engineer` → `opencode-go/gpt-5.6-luna`, `doc-writer` → `opencode-go/claude-haiku-5-5`, `performance-optimizer` → `opencode-go/minimax-m4`, `refactor-specialist` → `opencode-go/kimi-k3.1-pro`, `security-auditor` → `opencode-go/subq-savant-1.5`, `test-writer` → `opencode-go/mimo-v2.6-flash`).
- Updated `README.md`, `AGENTS.md`, `agent-dist/bootstrap/quinotospec-bootstrap.md`, `agent-train/SKILL.md`, `agent-config/SKILL.md`, `docs/ARCHITECTURE.md` and `docs/ADVANCED-USAGE.md` with current OpenCode Go models, zero-cost `opencode/*` alternatives, and guidance on advisory `model_suggestion` vs OpenCode's runtime `model` field.
- Extended `AGENTS-template.md` and `update_agents.py` to render an `## Agents and Models` table from `agent-dist/agents/` frontmatter.
- Added regression tests in `tests/test-agents.py` covering defaults/frontmatter sync, retired model ID absence, and generated `AGENTS.md` model rows (TDD RED observed before GREEN).

**Time Saved**: ~1h (AI: 10m vs Human: 1h)
