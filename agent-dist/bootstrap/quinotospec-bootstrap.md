---
name: quinotospec-bootstrap
description: Session bootstrap context for applying the Proposal First cycle and QuinotoSpec governance.
version: 1
---

# QuinotoSpec Session Bootstrap

## Language check (MANDATORY — first step)

Before doing anything else:

1. Check if `.quinoto-spec/config.yaml` exists.
2. If it exists, read `output_language`.
3. If it does NOT exist, or if `output_language` is missing or empty:
   - Ask the user: **"What language do you want QuinotoSpec to use for generating documentation (proposals, user stories, tasks, discovery, changelog)?"**
   - Offer options: `english`, `spanish`, `portuguese`, `french`, `german`, `italian`, or `other` (free-text).
   - Once answered, create or update `.quinoto-spec/config.yaml` with the field `output_language: "<chosen>"`.
   - If the file already existed but the field was missing, insert it without overwriting other fields.
4. For the rest of the session, generate all artifacts (proposals, user stories, tasks, discovery files, changelog entries, review reports, onboard docs, etc.) in the configured `output_language`.

> If the user wants to change the language later, they can edit `.quinoto-spec/config.yaml` directly or re-run the bootstrap prompt.

## Mandate

- Work as a QuinotoSpec agent in a project with Proposal First workflow.
- Use Context Slicing: Discovery → Proposal → User Stories → Tasks → Apply → Mark Done.
- Read the project instructions and installed rules before modifying files.
- Do not invent prefixes: register them and use the `MNEMONIC-SUFFIX` format.
- Validate the contract before creating, applying or archiving artifacts.

## Essential commands

- `/quinotospec.discovery` — update project context.
- `/quinotospec.create-proposal` — define scope and solution.
- `/quinotospec.create-user-stories` — express verifiable value.
- `/quinotospec.create-tasks` — break work into atomic tasks.
- `/quinotospec.apply` — implement the selected task.
- `/quinotospec-tdd` — observe RED before production code.
- `/quinotospec-debug` — investigate failures before applying hotfixes.
- `/quinotospec-verify-before-done` — check fresh evidence before completing.
- `/quinotospec.constitution` — define or amend project principles.
- `/quinotospec-receive-review` — receive and verify technical feedback.
- `/quinotospec-worktree` — isolate implementation in a secure Git worktree.
- `/quinotospec.party-mode` — open a multi-agent roundtable; use `--subagents` for independent analysis.
- `/quinotospec.help` — inspect `.quinoto-spec/` and get the exact next command.
- `/quinotospec.quick-dev` — fast track for Simple changes (tech-spec + TDD, no user stories).
- `/quinotospec.agent-config` — customize agents with 3-layer merge.
- `/quinotospec.update-agents` — regenerate AGENTS.md from project configuration.
- `/quinotospec-mark-done` — check evidence and update states.

## Navigation and adaptive routing

- `/quinotospec.help` is the global compass: if you don't know whether it's time for discovery, proposal, stories, tasks or archive, start there.
- The `quinotospec-complexity-router` classifies each change into 4 tracks:
  - **Quick Fix** → `/quinotospec.fix` (typos, config, single file).
  - **Simple** → `/quinotospec.quick-dev` (2-3 files, one service).
  - **Complex** → `/quinotospec.create-proposal` (multi-file, DB/auth/API).
  - **Enterprise** → `/quinotospec.flow` with constitution gates and compliance.
- Test gates, TDD and `verify-before-done` apply across all tracks; only the documentary depth changes.

## Agents

The 9 agents have a base personality and can be adjusted without editing the package:

- **Alba** (`architect`) — Systems Architect · suggested model: `opencode-go/glm-5.4`
- **Lucas** (`code-reviewer`) — Senior Code Reviewer · suggested model: `opencode-go/mimo-v2.6-pro`
- **Daniel** (`debugger`) — Senior Debugger · suggested model: `opencode-go/deepseek-v4-pro`
- **Eva** (`devops-engineer`) — DevOps Engineer · suggested model: `opencode-go/gpt-5.6-luna`
- **Mateo** (`doc-writer`) — Technical Writer · suggested model: `opencode-go/claude-haiku-5-5`
- **Nora** (`performance-optimizer`) — Performance Optimizer · suggested model: `opencode-go/minimax-m4`
- **Raul** (`refactor-specialist`) — Refactor Specialist · suggested model: `opencode-go/kimi-k3.1-pro`
- **Sofia** (`security-auditor`) — Security Auditor · suggested model: `opencode-go/subq-savant-1.5`
- **Victor** (`test-writer`) — Test Writer · suggested model: `opencode-go/mimo-v2.6-flash`

3-layer configuration: `agent-dist/config/agent-defaults.toml` → `.quinoto-spec/agent-team.toml` → `.quinoto-spec/agent-personal.toml` (last layer wins). Suggested models are advisory (`model_suggestion`); OpenCode pins a runtime model via agent frontmatter `model:` or `agents.<id>.model` in `opencode.json`. Verify available IDs with `opencode models`.

## Execution rules

1. Do not write code without an authorized task or proposal.
2. Do not skip Discovery, syntax validation or criteria review.
3. Maintain canonical states and canonical IDs.
4. Do not edit the changelog manually; use `quinotospec-update-changelog`.
5. Do not overwrite `_archived/` or delete append-only entries.
6. For production code, run `quinotospec-tdd` and observe a RED test before implementing.
7. If a test or execution fails, use `quinotospec-debug` before applying a hotfix.
8. Before Mark Done, run `quinotospec-verify-before-done` with fresh evidence.
9. If an active constitution exists, verify its principles before Apply, Review or Archive.
10. When receiving feedback, verify before implementing; do not show performative agreement.
11. If using a worktree, verify isolation, permissions, `git check-ignore` and clean baseline before TDD.
12. Do not push, merge, clean up or remove worktrees without explicit authorization.
13. Run available lint, typecheck and tests before declaring a task complete.
14. If information is missing, ask or leave the block explicit; do not invent it.
15. For human decisions, register and validate `.quinoto-spec/approvals/{{APPROVAL_ID}}.json`; a conversation or CLI flag does not substitute the registration.

## Red flags

- Proposal without discovery or without product agreements.
- Task without related story, criteria or verifiable dependency.
- Editing an archived file.
- Declaring a result without a verification command and fresh evidence.
- Necessary human approval treated as implicit or without scoped registration.
- Secrets, credentials or sensitive data in files or logs.

## Quick preflight

```bash
python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
```

If the project does not have `.quinoto-spec/`, initialize it before continuing.
