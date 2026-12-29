# QuinotoSpec: Hird Edition

> **STATUS: BETA / RELEASE CANDIDATE (HIRD EDITION; GATE 0 + F3.2 + F3.3)**
> Methodology and agent configuration system for AI-assisted development.
> "Proposal First" / "Context Slicing" workflow to maximize accuracy and minimize hallucinations.

<div align="center">

  ![Version](https://img.shields.io/badge/version-3.5.1-blue)
  ![License](https://img.shields.io/badge/license-MIT-green)
  ![IDEs](https://img.shields.io/badge/IDEs-OpenCode%20%7C%20Cursor%20%7C%20Claude%20%7C%20Cline%20%7C%20Antigravity-orange)
  ![Workflows](https://img.shields.io/badge/workflows-50-purple)
  ![Skills](https://img.shields.io/badge/skills-96-purple)
  ![Rules](https://img.shields.io/badge/rules-18-red)
  ![Bash](https://img.shields.io/badge/bash-4.0%2B-yellow)

  <img src="docs/assets/tiwaz3.5.jpeg" alt="QuinotoSpec v3.5.1 — Warband: Hird Edition" width="800" />

</div>

## How QuinotoSpec compares

QuinotoSpec v3.5.1 combines the practices of the four reference frameworks analyzed for this release into a single, IDE-installable methodology. The table below is a qualitative snapshot of their primary focus, not a feature audit; QuinotoSpec's beta and experimental surfaces are detailed in the [Maturity status](#maturity-status-gate-0--f32--f33) right below.

| Capability | **QuinotoSpec** | Superpowers | OpenSpec | Spec-Kit | BMAD-METHOD |
|------------|-----------------|-------------|----------|----------|-------------|
| Primary focus | Full SDLC methodology + governance + IDE config | Engineering discipline (TDD, debug, verify) | Spec-driven changes with delta specs | Constitution + CLI workflow engine | Persona-driven agent teams |
| Discovery → Proposal → Stories → Tasks | ✅ Canonical artifact contract and IDs | — | ◐ Change artifacts (proposal/design/tasks) | ◐ Spec → plan → tasks | ◐ Planning workflows |
| Context slicing | ✅ 8 discovery files + progressive slicing | ◐ Skills loaded on demand | ◐ Delta spec slices | ◐ Constitution + specs | ◐ Onboarding docs |
| Delta specs and merge engine | ✅ ADDED / MODIFIED / REMOVED / RENAMED | — | ✅ Core delta-spec workflow | — | — |
| Artifact DAG and state | ✅ YAML schema, dependency-aware state | — | ✅ DAG with topological sort | ◐ Sequential workflow steps | ◐ Sequential workflow steps |
| Rules and executable gates | ✅ 18 rules, contract validator, read-only dispatcher | ◐ Discipline skills | ◐ Validation commands | ✅ Constitution + quality checks | ◐ Quality gates / DOK |
| TDD, debugging, verification | ✅ Skills + structured evidence validation | ✅ Core focus | — | — | ◐ Test/QA steps |
| Named agents and Party Mode | ✅ 9 personas, 3-layer config, roundtable | — | — | — | ✅ Personas + Party Mode |
| Adaptive complexity routing | ✅ Quick Fix / Simple / Complex / Enterprise | — | — | — | ✅ Scale-adaptive tracks |
| Local extensions and presets | ✅ Extensions, presets, 4-layer template resolver | ◐ Composable skills | ◐ Custom schemas | ✅ Extensions and presets | ✅ Modular agents/workflows |
| Traceability | ✅ Append-only changelog v2, JSON approvals, SHA-256 backups | ◐ Git worktrees | ◐ Change archive | ◐ Spec history | ◐ Generated docs |
| Multi-IDE installation | ✅ OpenCode, Cursor, Claude Code, Cline, Antigravity | ◐ IDE-specific skills/plugins | ◐ CLI + IDE-agnostic | ◐ CLI + IDE-agnostic | ◐ IDE-agnostic |

✅ native / core capability · ◐ partial or adapter-based · — not a primary focus

See [`V3_ROADMAP.md`](V3_ROADMAP.md) for the feature-by-feature provenance of each capability.

## Maturity status (Gate 0 + F3.2 + F3.3)

Version 3.5.1 is published as a **beta / release candidate** of Hird Edition. Proposal First and Context Slicing are the product foundation, but some capabilities still depend on agent instructions or partial validators. F1.1–F1.7 add session bootstrap, engineering discipline with evidence validation, constitution, verified review feedback, and optional worktree isolation; Gate 0 includes a read-only dispatcher, validated technical evidence, verifiable backups, and structured human approvals. F2.3 and F2.4 add local extensions/presets, template resolution, and dynamic `AGENTS.md` generation; F3.2 integrates Party Mode into session bootstrap and F3.3 adds native OpenCode v2 support; F3.5/F4.2 add contextual help and adaptive routing; the known limitations below remain in force.

| Surface | Status | Known limitation |
|---------|--------|-----------------|
| Main Discovery → Apply flow | Beta | Needs one artifact contract and executable gates |
| Delta specs and DAG | Beta | Parser and merge coverage is still incomplete |
| Changelog v2 | Beta | Some consumers still require a v1 compatibility path |
| Rules and validation | Beta | Read-only dispatcher covers observable checks and structured human approvals; real execution remains deferred |
| Extensions and presets | Beta | Local sources only; no remote downloads, package signing, or automatic hooks |
| Dynamic AGENTS | Beta | `config.yaml` is the source of truth and the IDE must restart after installation |
| Party Mode | Experimental | The roundtable and subagents depend on the IDE tools |
| Backup engine | Beta | SHA-256 backups and transactional restore; disaster recovery remains out of scope |
| Human decisions | Beta | JSON approvals require subject/action scope; identity proof remains external |
| TDD/debug/verify discipline | Beta | Fresh records are validated; real execution and human decisions remain agent-driven |
| Review feedback | Prompt-only | Feedback must be verified before implementation; no performative agreement |
| Worktrees | Prompt-only | Isolation depends on native tools or Git and agent-side verification |
| Session bootstrap and hooks | Beta | OpenCode, Cursor, and Claude Code require an IDE restart after install |
| Nordic helpers | Experimental | Huginn & Muninn, Skald, and Norns need full implementation |
| Installer, backup, and Git operations | Beta | Installer has staging, ownership manifest, and rollback; cross-repository disaster recovery remains out of scope |

The full maturity matrix is in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and the artifact contract is in [`docs/ARTIFACT-CONTRACT.md`](docs/ARTIFACT-CONTRACT.md). F1.1–F1.7, F2.3–F2.5, F3.2, and F3.3 are approved exceptions to the feature freeze: session bootstrap, engineering discipline, constitution, verified review feedback, worktrees, local extensibility, Party Mode bootstrap, and native OpenCode v2 support; F3.1 and F3.5 remain planned.

**Hird Edition** - The tree that connects the 9 realms of AI-assisted development. Now with **The Tiwaz Rune**: formal code entropy analysis.

## Quick Start

```bash
# 1. Clone the package
git clone https://github.com/Quinoto-Tech/QuinotoSpec.git
cd QuinotoSpec

# 2. Install for your IDE
./install.sh --opencode --global    # OpenCode
./install.sh --cursor --global      # Cursor
./install.sh --claude --global      # Claude Code
./install.sh --cline --global       # Cline
./install.sh --antigravity --global  # Antigravity (AGY)

# 3. In your project, run discovery
@quinotospec.discovery

# 4. Create your first proposal
@quinotospec.create-proposal
```

### Try it in 5 minutes (nothing to install)

The repo ships a playground with the pipeline already generated — discovery (8 files), proposal, stories, tasks and changelog:

```bash
cd examples/python-fastapi
pip install -r requirements.txt && pytest -v          # green suite
cat .quinoto-spec/proposals/users-api/proposal.md    # what a proposal looks like
cat .quinoto-spec/changelog/*.md                     # what the delivery log looks like
```

See [`examples/README.md`](examples/README.md) for the guided tour.

### Not every change deserves the full pipeline

The gate is proportional to the change, not to the ceremony:

- **Quick Fix** (typo, config, one file): `@quinotospec.fix`
- **Simple** (2-3 files, one service): `@quinotospec.quick-dev` — light tech-spec + TDD, no user stories
- **Complex / Enterprise**: discovery → proposal → stories → tasks (`@quinotospec.create-proposal`)

## Table of Contents

- [The Problem](#the-problem)
- [How QuinotoSpec compares](#how-quinotospec-compares)
- [Maturity status (Gate 0 + F3.2 + F3.3)](#maturity-status-gate-0--f32--f33)
- [Use Cases](#use-cases)
- [Why QuinotoSpec](#why-quinotospec)
- [Installation](#installation)
- [Philosophy](#philosophy-proposal-first--context-slicing)
- [Workflow](#workflow)
  - [1. Discovery](#1-discovery)
  - [2. Create Technical Proposal](#2-create-technical-proposal)
  - [3. User Stories](#3-generate-user-stories)
  - [4. Technical Tasks](#4-generate-technical-tasks)
  - [5. Implementation](#5-implementation-apply)
- [Workflows](#workflows)
- [Skills](#skills)
- [Skills ↔ Workflows Dependency Map](#skills--workflows-dependency-map)
- [Rules](#rules)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## The Problem

When AI agents operate on an unstructured codebase, the inevitable happens:

| Symptom | What Happens | Impact |
|---------|-------------|--------|
| **Cascade hallucinations** | The agent lacks delineated context and "invents" design decisions | Code gets implemented that misses the real problem |
| **Context overflow** | The entire project is loaded into the prompt, but the agent can't distinguish relevant from accessory | Wasted tokens, vague responses, inconsistencies |
| **Untraceable changes** | Nobody knows what the agent decided, why, or what it affected | Invisible tech debt growing with each iteration |
| **Silent overwrites** | The agent rewrites entire files without preserving prior work | Lost user stories, tasks, product agreements |
| **Blind onboarding** | Each session starts from scratch, with no project memory | Repeated errors, inconsistent features, frustration |

The result: broken promises, refactors that make things worse, and teams that distrust the agent because "it doesn't follow what was asked."

The root cause is not the model — it is the **absence of a structured contract** between human and agent.

---

## Use Cases

### New project with AI from day one

You're starting a project and want the agent to build on solid foundations from the very first line of code. You run `@quinotospec.discovery`, the agent maps the stack and generates 8 context files. From there, every proposal, story, and task stems from a documented, verifiable base — not assumptions.

### From-scratch project with automatic scaffolding

The directory is empty — not a single line of code. You run `@quinotospec.init`, the agent detects there's no project and launches an interactive wizard: language? framework? testing? database? You pick Python + FastAPI + Poetry + pytest + SQLite. The agent runs `poetry new`, installs dependencies, creates `.gitignore`, `README.md` and the `.quinoto-spec/` structure. Also accepts `--stack python:fastapi:poetry:pytest:sqlite` to skip the wizard entirely.

### Developer onboarding to the project

A new team member needs to understand the codebase fast. `@quinotospec.onboard developer` generates a technical onboarding document: architecture, endpoints, tech debt, conventions. Productive in hours, not weeks.

### Critical module migration or refactor

You have a high-debt module that needs rewriting. Instead of asking the agent to "refactor this" and crossing your fingers, you create a proposal with `@quinotospec.create-proposal`, break it down into user stories, generate atomic tasks, and the agent executes them one by one with precise context. If something fails, there's rollback and changelog.

### Multi-service project with cross-dependencies

Your project has 3 services communicating with each other. The global context is huge and confusing. `@quinotospec.stack-discovery` consolidates discovery across all services, and `@quinotospec.dependency-graph` maps inter-service dependencies. The agent operates with clarity on what each change affects.

### Sprint with multiple parallel tasks

You have 15 tasks that need to advance in parallel. `@quinotospec.battle-frenzy` launches subagents in parallel, each with its isolated context. Blood-Bond analyzes your work patterns and predicts which task you should tackle next.

### Audit of what the agent did

You need to know what changed, why, and whether it meets acceptance criteria. `@quinotospec.review` checks branch/PR against user stories. `@quinotospec-metrics` calculates compliance. The changelog updates automatically — never edited manually.

---

## Why QuinotoSpec

### Proposal First, not Prompt First

Most AI workflows follow the "ask, wait, verify" pattern. QuinotoSpec reverses the order: **first define what you want (proposal), then execute.** This eliminates the primary source of errors — the ambiguity of the initial prompt.

### Context Slicing, not Context Dumping

Instead of loading the entire project into every model call, QuinotoSpec refines context progressively:

```
Discovery (global) → Proposal (initiative) → Delta Specs (incremental) → User Story (value) → Task (atomic)
```

At each step, the agent receives **less context but more precise**. Fewer tokens, less noise, fewer hallucinations.

### Delta Specs: Incremental Specifications

QuinotoSpec uses **delta specs** to describe system changes. Instead of rewriting the full specification each time:

- **ADDED**: New requirements being introduced
- **MODIFIED**: Existing requirements that change (with `Was:` and `Reason:`)
- **REMOVED**: Requirements being eliminated (with `Reason:` and `Migration:`)
- **RENAMED**: Renamed requirements

When archiving a proposal, the **merge engine** applies the deltas to `specs/` — the canonical source of truth, organized by domain/service. This makes QuinotoSpec work for both greenfield and brownfield projects.

### Traceability by Design

Every change is recorded in an immutable changelog (rule #1: never edit manually). Every task has an ID with a registered prefix. Every proposal is archived when completed. No ghost changes.

### Governance, not just Execution

QuinotoSpec is not a prompt file — it's a **rule system**. 18 strict rules that the agent must follow, validated with `@quinotospec-validate` and `/quinotospec-rules-enforce`. If a product agreement is empty, the workflow blocks. If a prefix is not registered, progress stops.

### Works with your agent, not instead of your agent

QuinotoSpec installs into your IDE (Cursor, OpenCode, Claude Code, Cline, or generic) and operates on your project. It's not a SaaS, not a wrapper — it's configuration + methodology + rules that transform how your agent works.

---

## Installation

```bash
# Clone and set permissions
chmod +x quinotospec-package/install.sh

# Run (interactive mode)
./quinotospec-package/install.sh

# Global installation (in ~/.config/)
./quinotospec-package/install.sh --opencode --global
```

The installer prompts for destination path and IDE:

| Flag | IDE | Destination |
|------|-----|-------------|
| `--opencode` | OpenCode | `.opencode/` or `~/.config/opencode/` (global) |
| `--cursor` | Cursor | `.cursor/` or `~/.cursor/` (global) |
| `--claude` | Claude Code | `.claude/` or `~/.claude/` (global) |
| `--cline` | Cline | `.cline/` or `~/.config/cline/` (global) |
| `--antigravity` | Antigravity (AGY) | `.agents/` or `~/.gemini/config/` (global) |
| `--global`, `--root` | - | Install in `~/.config/`, `~/.cursor/`, `~/.claude/` or `~/.gemini/config/`, ignoring project directory |
| `--opencode-major` | - | Force OpenCode major version (1 or 2) instead of auto-detection |
| (default) | Generic | `.agent/` |

OpenCode: `--opencode` auto-detects v1 vs v2 (`opencode --version`). Use `--opencode-major 2` to force v2 if the binary is not in PATH. The v1 path (`plugins/opencode/quinotospec-plugin.js`) is **legacy**: it is only installed with OpenCode 1.x and receives no new features; v2 is the recommended path.

Each installation is prepared in staging, verified, and committed with a `.quinoto-spec/ownership.json` manifest. If a stage fails, `install.sh` restores the configuration and `AGENTS.md`; uninstall removes only intact managed files and preserves foreign files. Legacy installations without a manifest require manual migration.

Maintainers validate the artifact with `bash scripts/package-release.sh <VERSION> <OUTPUT_DIR>` and `bash scripts/smoke-release.sh <ARCHIVE>`; the smoke test installs and uninstalls from the extracted tarball.

Restart the IDE after installation to load the session bootstrap and hooks.

### Global Installation

Install once and available in all your projects:

```bash
# OpenCode global
./quinotospec-package/install.sh --opencode --global

# Cursor global
./quinotospec-package/install.sh --cursor --global

# Claude Code global
./quinotospec-package/install.sh --claude --global

# Antigravity global
./quinotospec-package/install.sh --antigravity --global
```

This creates the config in `~/.config/opencode/`, `~/.cursor/`, `~/.claude/`, or `~/.gemini/config/` depending on the IDE.

### Dependencies

| Dependency | Required | Purpose |
|------------|----------|---------|
| Bash 4.0+ | Yes | Run installer |
| Git | Yes | Version control |
| Python 3.8+ | Yes | Contract parser and deterministic validators |

---

## Philosophy: "Proposal First" & "Context Slicing"

1. **Proposal First**: Before writing code, write a proposal. Prevents spaghetti code and ensures approved design.

2. **Context Slicing**: Context is progressively refined:
   - **Discovery** → Global Context (entire project)
   - **Proposal** → Initiative Context (only what's relevant)
   - **User Histories** → Value Context (what and for whom)
   - **Task** → Atomic Context (precise instructions)

---

## Workflow

```
Discovery → Proposal → User Stories → Tasks → Implementation → Changelog → Archive
```

### 1. Discovery

Generates documentation of the project's current state.

```bash
@quinotospec.discovery                          # Full discovery (8 files)
@quinotospec-stack-detect                       # Detect tech stack
@quinotospec.stack-discovery                    # Multi-service discovery
@quinotospec.refresh-discovery                  # Update only changed files
```

**Output**: `.quinoto-spec/discovery/` (8 Markdown files).

### 2. Create Technical Proposal

Defines the high-level solution.

```bash
@quinotospec.create-proposal
```

**Output**: `.quinoto-spec/proposals/{slug}/proposal.md`

### 3. Generate User Stories

Breaks down the proposal into value requirements.

```bash
@quinotospec.create-user-stories --slug {SLUG}
```

**Output**: `.quinoto-spec/proposals/{slug}/user-stories.md`

### 4. Generate Technical Tasks

Converts stories into executable steps.

```bash
@quinotospec.create-tasks --slug {SLUG}                    # All stories
@quinotospec.create-tasks --slug {SLUG} --single {US_ID}  # Single story
```

**Output**: `.quinoto-spec/proposals/{slug}/{US_ID}_tasks.md`

### 5. Implementation (Apply)

Executes tasks one by one.

```bash
@quinotospec.apply --task-id {TASK_ID}
@quinotospec.apply --task-id {TASK_ID} --worktree
```

Actions: Reads context → Confirms branch and worktree → Isolates and runs baseline → Implements → Runs tests → Updates changelog → Suggests next task.

---

## Workflows

| Workflow | Command | Description |
|----------|---------|-------------|
| **Discovery** | `@quinotospec.discovery` | Generates 8 project documentation files |
| **Stack Detect** | `@quinotospec-stack-detect` | Identifies tech stack (languages, frameworks, tests) |
| **Stack Discovery** | `@quinotospec.stack-discovery` | Consolidated discovery for multi-service projects |
| **Refresh Discovery** | `@quinotospec.refresh-discovery` | Updates only affected discovery files |
| **Brainstorm** | `@quinotospec.brainstorm` | Pre-proposal brainstorm (PRD+RFC mix). Always runs Party Mode and uses discovery + changelog as context |
| **Create Proposal** | `@quinotospec.create-proposal` | Creates technical proposal with sequential prefix |
| **Create PRD** | `@quinotospec.create-prd` | Creates a Product Requirements Document |
| **Create RFC** | `@quinotospec.create-rfc` | Creates an interactive RFC with proposal seed (compatible with create-tasks) |
| **Create User Stories** | `@quinotospec.create-user-stories` | Generates user stories from proposal |
| **Create Tasks** | `@quinotospec.create-tasks` | Generates technical tasks from user stories |
| **Apply** | `@quinotospec.apply` | Implements a specific technical task |
| **Review** | `@quinotospec.review` | Reviews branch/PR against acceptance criteria |
| **Review Handoff** | `@quinotospec.review-handoff` | Generates the code review guide for the human reviewer once a proposal is complete |
| **Archive** | `@quinotospec.archive` | Archives completed proposals, stories, or tasks |
| **Status** | `@quinotospec.status` | Project status dashboard |
| **Onboard** | `@quinotospec.onboard` | Generates onboarding document by role |
| **Agent Train** | `@quinotospec.agent-train` | Creates custom agents with model suggestions |
| **Blood-Bond** | `@quinotospec.blood-bond` | Proactive prediction based on work patterns |
| **Battle Frenzy** | `@quinotospec.battle-frenzy` | Parallel execution of multiple massive tasks |
| **Mjolnir Refactor** | `@quinotospec.mjolnir-refactor` | Aggressive rewrite of modules with high technical debt |
| **Dependency Graph** | `@quinotospec.dependency-graph` | Inter-service dependency map and contract drift |
| **Distribute** | `@quinotospec.distribute` | Distributes artifacts to microservices |
| **Sprint Init** | `@quinotospec.sprints.init` | Initializes sprint structure |
| **Sprint Create** | `@quinotospec.sprint.create` | Creates a new sprint with configuration |
| **Sprint Plan** | `@quinotospec.sprint.plan` | Generates optimal sprint plan |
| **Heimdallr** | `@quinotospec.heimdallr` | STRIDE + DREAD threat analysis with mitigations |
| **Tiwaz Rune** | `@quinotospec.tiwaz-rune` | Formal entropy analysis (Shannon v2 + proxy v1) with remediation plan |
| **Fix** | `@quinotospec.fix` | Resolves bugs and minor fixes without formal proposal — fast, documented, with tests |
| **Help** | `@quinotospec.help` | Inspects `.quinoto-spec/` and recommends the exact next command |
| **UI** | `@quinotospec.ui` | Local read-only web dashboard: proposals, tasks, changelog, discovery and constitution *(in development)* |
| **Visual review** | `@quinotospec.review --playwright` | Reviews proposal rendering with Playwright; offers app install or MCP setup *(experimental)* — see [docs/PLAYWRIGHT-REVIEW.md](docs/PLAYWRIGHT-REVIEW.md) |
| **Quick Dev** | `@quinotospec.quick-dev` | Fast lane for Simple changes: light tech-spec + TDD without user stories |
| **Flow** | `@quinotospec.flow` | Enterprise orchestrator: full SDLC with constitution gates, compliance and human approval |
| **Agent Config** | `@quinotospec.agent-config` | Configures agents with a 3-layer merge (defaults → team → personal) |
| **Pre-commit** | `@quinotospec.pre-commit` | Quick pre-commit check (tests + validate + rules) |
| **Release** | `@quinotospec.release` | Automates version bump, changelog consolidation, and tagging |
| **Init** | `@quinotospec.init` | Initializes `.quinoto-spec/` structure from scratch. If the project is empty, offers an interactive wizard to generate a scaffold with the desired stack |
| **Specs Init** | `@quinotospec.specs-init` | Initializes `specs/` with requirements from discovery or existing proposals |
| **Schema Fork** | `@quinotospec.schema-fork` | Creates custom YAML schema of the artifact DAG |
| **Party Mode** | `@quinotospec.party-mode` | Multi-agent roundtable — in-character debate between specialized agents |
| **Changelog View** | `@quinotospec.changelog-view` | View consolidated changelog (v2 + v1) with filters |
| **Retrospective** | `@quinotospec.retrospective` | Retrospective with metrics and patterns from completed proposals |
| **Health** | `@quinotospec.health` | Detects orphan files and inconsistencies in `.quinoto-spec/` |
| **Cleanup** | `@quinotospec.cleanup` | Cleans stale branches, temp scripts, and inactive proposals |

### Special Workflows Detail

#### Sprint Planning (3 steps)

```
@quinotospec.sprints.init      → Base team configuration
@quinotospec.sprint.create     → Create sprint with dates and priorities
@quinotospec.sprint.plan       → Assigned task plan
```

**Generated structure:**
```
.quinoto-spec/sprints/
├── base-config.yml
└── sprint-001/
    ├── sprint-config.yml
    ├── sprint-plan.md
    └── proposals/
```

#### Agent Train

Suggests models and agent types based on project analysis. Model IDs below match the current OpenCode catalog — run `opencode models` to list the models enabled in your account:

| Complexity / Need | Suggested Model (OpenCode Go) | Zero-cost Alternative (`opencode`) |
|-------------------|-------------------------------|-----------------------------------|
| Low (simple tasks, < 20 files) | `opencode-go/mimo-v2.6-flash` | `opencode/big-pickle` |
| Medium (20–100 files) | `opencode-go/mimo-v2.6-pro` | `opencode/deepseek-v4.1-flash-free` |
| High (> 100 files, complex logic) | `opencode-go/glm-5.4` | `opencode/hy4-flash-free` |
| Multimodal (text, image, audio, video) | `opencode-go/mimo-v2.6-pro` | `opencode/mimo-v2.6-flash-free` |

```bash
@quinotospec.agent-train --suggest               # Automatic suggestions
@quinotospec.agent-train --model opencode-go/mimo-v2.6-pro --type subagent
@quinotospec.agent-train --model opencode-go/mimo-v2.6-flash --type subagent
```

#### Built-in Agents and Model Suggestions

The 9 built-in personas in `agent-dist/agents/` ship with a role-specific `model_suggestion` in frontmatter (also exposed via `agent_config.py` from `agent-defaults.toml` and overridable in `.quinoto-spec/agent-team.toml` or `agent-personal.toml`):

| Persona | Agent ID | Specialization | Suggested Model | Why |
|---------|----------|----------------|-----------------|-----|
| Alba | `architect` | System design & technical decisions | `opencode-go/glm-5.4` | Flagship reasoning, 1M context, text/image/PDF input |
| Lucas | `code-reviewer` | Code quality & security review | `opencode-go/mimo-v2.6-pro` | Balanced code reasoning, 1M context, low cost |
| Daniel | `debugger` | Bug hunting & root cause analysis | `opencode-go/deepseek-v4-pro` | Deep analytical reasoning for stack traces and hypotheses |
| Eva | `devops-engineer` | CI/CD, IaC & deployments | `opencode-go/gpt-5.6-luna` | Fast tool/config generation, 1M+ context, low cost |
| Mateo | `doc-writer` | Technical writing & onboarding | `opencode-go/claude-haiku-5-5` | Clear technical prose, 1M context, low cost |
| Nora | `performance-optimizer` | Profiling & bottleneck analysis | `opencode-go/minimax-m4` | Strong analytical/code balance, 1M context, multimodal |
| Raul | `refactor-specialist` | Refactoring & legacy modernization | `opencode-go/kimi-k3.1-pro` | Large code rewrites with 1M context and up to 1M output tokens |
| Sofia | `security-auditor` | STRIDE/DREAD & vulnerability analysis | `opencode-go/subq-savant-1.5` | 4M context window for whole-repo threat analysis |
| Victor | `test-writer` | TDD & test generation | `opencode-go/mimo-v2.6-flash` | Fast, low-cost generation of many test cases, 1M context |

**Zero-cost models (`$0` input/output on the `opencode` provider):** `opencode/big-pickle` (text), `opencode/mimo-v2.6-flash-free` (multimodal), `opencode/deepseek-v4.1-flash-free` (text/image), `opencode/hy4-flash-free` (1M context) and `opencode/muse-ember-1.1-free` (long-context docs/PDF). Subject to OpenCode free-tier availability and rate limits.

**How `model_suggestion` relates to OpenCode's `model`:**

- `model_suggestion` is **advisory metadata** (used by QuinotoSpec suggestions and `agent_config.py`); it never forces a provider your account may not have. Without a configured model, an OpenCode subagent inherits the parent session's model.
- To **pin** a model in OpenCode, set `model: <provider>/<model>` in the agent's frontmatter (`.opencode/agents/<id>.md` or `~/.config/opencode/agents/<id>.md`) or in `opencode.json` under `agents.<id>.model` (OpenCode v2) / `agent.<id>.model` (OpenCode v1).
- To override only QuinotoSpec's suggestion for your team or yourself, set `model_suggestion = "<provider>/<model>"` under `[agents.<id>]` in `.quinoto-spec/agent-team.toml` or `.quinoto-spec/agent-personal.toml`.
- OpenCode renames and retires model IDs over time: run `opencode models` and pick models returned by your installation.

#### Battle Frenzy (Swarm Mode)

Runs multiple subagents in parallel for massive tasks.

```bash
@quinotospec.battle-frenzy "Migrate 10 endpoints to v2"
@quinotospec.battle-frenzy --dry-run "Create tests for multiple modules"
```

#### Party Mode (Multi-Agent Roundtable)

Brings specialized agents together for in-character roundtable discussion and debate.

```bash
# Standalone roundtable
@quinotospec.party-mode "Monolith or microservices for the payment module?"
@quinotospec.party-mode "Review API security" --agents security-auditor,architect

# Integrated into proposals — the council debates before drafting
@quinotospec.create-proposal "Refactor authentication layer" --party
@quinotospec.create-proposal "New notification system" --party architect,test-writer

# Integrated into RFCs — the council debates context and proposal
@quinotospec.create-rfc "Feature flags in staging" --party
```

#### Elephant-Goldfish (Fresh-Context Review)

Inspired by Google's *Elephant-Goldfish* model, this separates two roles to avoid the bias of an agent that both drafts and reviews in the same thread:

- **Elephant**: deep context, explores and drafts (proposal, tech-spec, or fix).
- **Goldfish**: reviewers with **isolated context** (fresh subagents) that audit without the prior conversation.
- **Human**: decides trade-offs and approves.

Unlike `--party` (shared context, seeks consensus), `--goldfish` isolates context and hunts for **blind spots**.

```bash
# Review a proposal/tech-spec with fresh lenses
@quinotospec.create-proposal "Add webhooks" --goldfish

# Brief shootdown + follow-up audit
@quinotospec.create-proposal "Redesign payments" --party --goldfish

# Code review with Goldfish (on top of the checklist)
@quinotospec.review TASK_ID=TSK-AUTH-001 BRANCH_NAME=feature/TSK-AUTH-001 --goldfish

# Fix: ambiguous root cause and/or diff audit
@quinotospec.fix --party "Intermittent scheduler bug"
@quinotospec.fix --goldfish "Race condition in payments"

# Quick Dev: approach and change audit
@quinotospec.quick-dev --party "Choose caching strategy"
@quinotospec.quick-dev --goldfish "Minor parser refactor"
```

**Optional flags (off by default, like `--party`):**

| Command | `--party` | `--goldfish` | `--goldfish` effect |
|---------|-----------|--------------|---------------------|
| `create-proposal` | Prior debate | Multi-lens shootdown | `concepts_brief.md` with GO/PIVOT/KILL verdict |
| `review` | — | Isolated review | `.quinoto-spec/reviews/<TASK_ID>-goldfish.md` |
| `fix` | Root cause / approach | Diff audit | `.quinoto-spec/reviews/<fix>-goldfish.md` |
| `quick-dev` | Tech-spec approach | Change audit | `.quinoto-spec/reviews/<slug>-goldfish.md` |

**Interaction rules:**

- If `--party` and `--goldfish` are both passed, run **`--party` first** (enrich) and **`--goldfish` after** (audit). Never in parallel.
- `--goldfish` requires fresh subagents. If the IDE cannot create them, only that layer is skipped (`fix`/`quick-dev`) or the Goldfish layer stops (`review`); it is never simulated.
- Both are optional while drafting or reviewing: without flags, the base flow is unchanged. The exception is completion (see **Goldfish gate** below).

**Goldfish gate (mandatory before completing a task):**

Even though `--goldfish` is optional while drafting or reviewing, closing a task requires a fresh-context pass: a subagent reads **only** the proposal and the tasks and explains the scope, the out-of-scope items, and the criterion that proves them. If it cannot, the gap belongs to the document and is fixed there, not answered on the reviewer's behalf. The result is recorded in `.quinoto-spec/evidence/<TASK_ID>/goldfish.json` and validated as evidence, so `quinotospec-mark-done` cannot complete without it.

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate \
  --root . --kind goldfish --task-id TSK-AUTH-a1b2-001 --require --json
```

#### Blood-Bond (Proactive Prediction)

Analyzes work patterns and predicts next actions.

```bash
@quinotospec.blood-bond --suggest   # Suggestions only
@quinotospec.blood-bond --profile   # Work profile only
@quinotospec.blood-bond --alerts    # Alerts only
```

#### Onboarding (Roles)

```bash
@quinotospec.onboard developer    # Technical focus
@quinotospec.onboard product       # Product/business focus
@quinotospec.onboard support       # Support/help desk focus
@quinotospec.onboard general       # Balanced view
@quinotospec.onboard simple        # Simple language, no jargon
```

#### Heimdallr (Threat Analysis)

Executes exhaustive security analysis using STRIDE + DREAD methodology.

```bash
@quinotospec.heimdallr --system "System description"
```

**Output:**
- Prioritized risk matrix (DREAD)
- Critical assets and trust boundaries identification
- Critical threats detail with actionable mitigations
- Report saved in `.quinoto-spec/threat-analysis/`

#### Tiwaz Rune (Entropy Analysis)

Runs a formal code entropy analysis using Shannon metrics (v2) and technical debt proxies (v1). Generates a composite score with a prioritized remediation plan.

```bash
@quinotospec.tiwaz-rune                              # Full analysis (formal + proxy)
@quinotospec.tiwaz-rune --service ./services/payments # Specific microservice
@quinotospec.tiwaz-rune --formal-only                 # Formal metrics only
@quinotospec.tiwaz-rune --proxy-only                  # Proxy metrics only
@quinotospec.tiwaz-rune --json                        # JSON + Markdown output
@quinotospec.tiwaz-rune --baseline                    # Compare with previous report
```

**Analysis phases:**
1. **Formal metrics (Shannon v2)**: dependency graph entropy, cyclomatic complexity, size distribution, churn, and configuration
2. **Proxy metrics (v1)**: complexity, coupling, configuration, dependencies, security, testing, and observability
3. **Composite score**: `S_final = 0.60 * H_total + 0.40 * S_proxy`
4. **Remediation plan**: immediate, short-term, and medium-term actions

**Entropy classification:**

| S_final | Classification |
|---------|----------------|
| 0.00–0.20 | Low entropy (healthy system) |
| 0.21–0.50 | Medium entropy (improvable) |
| 0.51–0.75 | High entropy (risky) |
| 0.76–1.00 | Critical entropy (immediate action) |

**Output:**
- Full report in `.quinoto-spec/tiwaz-rune/YYYYMMDD-hhmm-entropy-report.md`
- Discovery integration (`07-findings-and-recommendations.md`)
- Critical alerts if `S_final >= 0.76`
- Remediation suggestions (`mjolnir-refactor`, `create-proposal`)

#### Init (Automatic Scaffold)

In an empty project, `@quinotospec.init` detects no code and offers an interactive wizard to choose the stack:

```bash
@quinotospec.init                                   # Interactive wizard (empty project)
@quinotospec.init --stack python:fastapi:poetry:pytest:sqlite  # Direct stack, no questions
@quinotospec.init --no-scaffold                     # Only .quinoto-spec/ structure, no wizard
@quinotospec.init --with-agents --stack rust:axum:cargo:stdlib:none  # Scaffold + AGENTS.md
```

**Automatic actions:**
- Initializes the project with the chosen package manager
- Installs framework, testing, and dependencies
- Generates `.gitignore` and `README.md` adapted to the stack
- Creates the base `.quinoto-spec/` structure
- If the project already has code, skips the wizard and only creates `.quinoto-spec/`

---

## Skills

### Basic Skills

| Skill | Command | Description |
|-------|---------|-------------|
| **Generate GitHub Branch** | `/quinotospec-generate-github-branch` | Creates branches with `feature/{TASK_ID}-description` convention |
| **File Creation** | `/quinotospec-file-creation` | Standardizes file creation and temp scripts |
| **Stack Detect** | `/quinotospec-stack-detect` | Identifies stack from configuration files |
| **Mark Done** | `/quinotospec-mark-done` | Marks tasks as completed and archives artifacts |
| **Update Changelog** | `/quinotospec-update-changelog` | Updates changelog automatically |
| **Entropy Calculator** | `/quinotospec-entropy-calculator` | Calculates entropy metrics (Shannon v2 + proxy v1) for Tiwaz Rune |
| **Validate** | `/quinotospec-validate` | System checks as preconditions for workflows |
| **Artifact Contract** | `/quinotospec-contract` | Canonical contract and parser for proposals, stories, tasks, IDs, and changelog |
| **Constitution** | `/quinotospec.constitution` | Generates and governs verifiable project principles |
| **Backup** | `/quinotospec-backup` | Creates and restores SHA-256 backups with safe staging |

### Engineering Discipline Skills

| Skill | Command | Description |
|-------|---------|-------------|
| **TDD** | `/quinotospec-tdd` | RED-GREEN-REFACTOR before production code |
| **Debug** | `/quinotospec-debug` | Reproduction, hypotheses, and root cause before fixes |
| **Verify Before Done** | `/quinotospec-verify-before-done` | Fresh evidence before changing completion states |
| **Receive Review** | `/quinotospec-receive-review` | Verifies feedback, avoids performative agreement, and controls YAGNI |
| **Worktree** | `/quinotospec-worktree` | Isolates Apply, verifies paths, and runs a clean baseline |

### Advanced Skills (Governance)

| Skill | Command | Description |
|-------|---------|-------------|
| **Rules Enforce** | `/quinotospec-rules-enforce` | Enforces rules. Modes: `strict` / `warning` |
| **Syntax Validate** | `/quinotospec-syntax-validate` | Validates QuinotoSpec file syntax |
| **Rollback** | `/quinotospec-rollback` | Undoes changes from failed workflows |
| **Metrics** | `/quinotospec-metrics` | Calculates compliance and productivity metrics |

### Blood-Bond Skills

| Skill | Description |
|-------|-------------|
| **Blood-Bond Analyzer** | Analyzes historical developer patterns |
| **Blood-Bond Monitor** | Detects inactivity and triggers proactive prediction |
| **Blood-Bond Predictor** | Generates predictions based on analysis |

### Swarm Skills (Battle Frenzy)

| Skill | Description |
|-------|-------------|
| **Swarm Executor** | Runs multiple subagents in parallel |
| **Swarm Task Splitter** | Splits massive tasks into parallelizable chunks |

### Onboarding Skills

| Skill | Description |
|-------|-------------|
| **Onboard Developer** | Developer-oriented onboarding |
| **Onboard Product** | Product/business-oriented onboarding |
| **Onboard Support** | Support/help desk-oriented onboarding |
| **Onboard General** | Balanced view onboarding |
| **Onboard Simple** | Plain language onboarding without jargon |

### Extension Skills

| Skill | Command | Description |
|-------|---------|-------------|
| **Extension Manager** | `/quinotospec-extension-manager` | Installs, updates, lists, and removes extensions/presets |
| **Template Resolver** | `/quinotospec-template-resolver` | Resolves overrides → presets → extensions → core |
| **Update Agents** | `/quinotospec.update-agents` | Generates AGENTS.md from config.yaml |
| **Pre-commit** | `/quinotospec-pre-commit` | Quick pre-commit check (tests + validate + rules) |
| **Suggest Next** | `/quinotospec-suggest-next` | Suggests the next task to execute |
| **Conflict Detector** | `/quinotospec-conflict-detector` | Detects conflicts between active proposals |
| **Estimate** | `/quinotospec-estimate` | Estimates proposal complexity |

### Navigation and Configuration Skills

| Skill | Command | Description |
|-------|---------|-------------|
| **Help** | `/quinotospec-help --json` | Recommends the next global command based on discovery, proposals, and tasks |
| **Complexity Router** | `/quinotospec-complexity-router` | Classifies the change as Quick Fix / Simple / Complex / Enterprise |
| **Flow** | `/quinotospec-flow` | Enterprise orchestrator with constitution gates, compliance and human approval |
| **Agent Config** | `/quinotospec-agent-config` | 3-layer merge of agent personality and rules |
| **UI** | `/quinotospec-ui` | Local read-only web dashboard over `.quinoto-spec/` (port 8765) *(in development)* |

### Nordic Skills (v3.2.0 — Hird Edition)

| Skill | Command | Description | Saga |
|-------|---------|-------------|------|
| **Norns** | `/quinotospec-norns --to X.Y.Z` | Weavers of Fate — atomic bump without drift (README/ARCH/manifest/validate sync) | Weaves version in every thread |
| **Huginn & Muninn** | `/quinotospec-huginn-muninn --pr` | Odin's Ravens — continuous Tiwaz + CI gate S≥0.76 | Fly and report degradation |
| **Skald** | `/quinotospec-skald --role developer` | Poet — unifies 5 onboard-* + bilingual README sync | Keeps the sagas |
| **Jormungandr** | `/quinotospec-jormungandr` | World Serpent — DAG cycle detection (Kahn) BLOCKING in --strict | Bites its own tail |
| **Valkyrie** | `/quinotospec-valkyrie` | Chooser — triage ranking impact/urgency/risk/debt | Chooses who goes to Valhalla |
| **Bifrost** | `/quinotospec-bifrost --sync` | Rainbow Bridge — multi-repo federation with git notes | Bridges Asgard-Midgard |
| **Mimir** | `/quinotospec-mimir "why?" --cite` | Wise Head — BM25 exact `file:line` citation, no external LLM | Living memory without hallucination |

### Recommended Integration

```bash
python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
@quinotospec-validate --full                                        # Precondition before critical workflows
@quinotospec-syntax-validate --type proposal --slug {SLUG}          # Before applying code
@quinotospec-mark-done --task-id TSK-AUTH-a1b2-001                 # After completing task
@quinotospec.review-handoff 2026-09-24-add-login                  # Code review guide for the human reviewer
@quinotospec-metrics --dashboard                                    # Metrics for retrospectives
```

---

---

## Skills ↔ Workflows Dependency Map

| Workflow | Skills Called |
|----------|---------------|
| **discovery** | `stack-detect`, `update-changelog` |
| **brainstorm** | `update-changelog` (always runs Party Mode) |
| **create-proposal** | `update-changelog` |
| **create-prd** | `mark-done` |
| **create-rfc** | *(none)* |
| **create-user-stories** | `update-changelog` |
| **create-tasks** | `update-changelog` |
| **apply** | `generate-github-branch`, `update-changelog`, `mark-done`, `blood-bond-monitor` |
| **review** | `update-changelog` |
| **review-handoff** | `update-changelog` |
| **archive** | `update-changelog` |
| **status** | `blood-bond-analyzer`, `blood-bond-predictor`, `update-changelog` |
| **onboard** | `onboard-{role}`, `update-changelog` |
| **agent-train** | *(none)* |
| **blood-bond** | `blood-bond-analyzer`, `blood-bond-predictor` |
| **battle-frenzy** | `swarm-task-splitter`, `swarm-executor` |
| **mjolnir-refactor** | `update-changelog` |
| **dependency-graph** | `update-changelog` |
| **distribute** | `update-changelog` |
| **refresh-discovery** | `update-changelog` |
| **stack-discovery** | `update-changelog` |
| **sprints.init** | *(none)* |
| **sprint.create** | *(none)* |
| **sprint.plan** | `update-changelog` |
| **heimdallr** | `update-changelog`, `blood-bond-monitor` |
| **tiwaz-rune** | `entropy-calculator`, `stack-detect`, `update-changelog`, `blood-bond-monitor` |
| **pre-commit** | `syntax-validate`, `rules-enforce` |
| **release** | `update-changelog` |
| **init** | `update-changelog` |
| **retrospective** | `update-changelog` |
| **health** | `update-changelog` |
| **cleanup** | `update-changelog` |

The `quinotospec-update-changelog` skill is the traceability backbone: 41 of 50 workflows call it to document their actions (directly or via delegated skill). **Norns** is the versioning backbone: atomic sync of 7 version files.

#### Quick Tutorial — Nordic

```bash
# 1. Drift-free versioning (Norns)
./scripts/update-version.sh 3.2.0              # atomic sync + CHANGELOG
/quinotospec-norns --to 3.2.0 --dry-run        # preview

# 2. Continuous observability (Huginn & Muninn)
bash agent-dist/skills/quinotospec-huginn-muninn/check.sh --json
# CI: .github/workflows/huginn-muninn.yml runs on PR + cron 06:00, blocks if S>=0.76

# 3. Living docs (Skald)
/quinotospec-skald --role developer
bash agent-dist/skills/quinotospec-skald/sync-readme.sh --check

# 4. Cycles (Jormungandr)
python3 agent-dist/skills/quinotospec-jormungandr/check.py agent-dist/templates/schema-template.yaml
./scripts/validate-all.sh --strict

# 5. Triage (Valkyrie)
/quinotospec-valkyrie

# 6. Federation (Bifrost)
/quinotospec-bifrost --init; /quinotospec-bifrost --sync

# 7. Memory (Mimir BM25)
python3 agent-dist/skills/quinotospec-mimir/index.py
python3 agent-dist/skills/quinotospec-mimir/search.py "TOTP 2FA"
```

---

## Rules

QuinotoSpec enforces 18 strict rules (defined in `agent-dist/rules/quinotospec-rules.md`):

| # | Rule | Severity | Description |
|---|------|----------|-------------|
| 1 | **Changelog** | STANDARD | Never edit manually. Always use `quinotospec-update-changelog` |
| 2 | **Prefixes & IDs** | STANDARD | All work must be tracked under a unique prefix (MNEMONIC-UUID, e.g. `AUTH-a1b2`) registered in `prefix-registry.md` |
| 3 | **Product Agreements** | BLOCKING | Check `08-product-and-agreements.md` before creating proposals |
| 4 | **No Overwrite** | STANDARD | Never overwrite `user-stories.md` or `*_tasks.md`. Use smart merge |
| 5 | **Archive Validation** | STANDARD | Verify `Status: Completed` before archiving |
| 6 | **Archive Convention** | STANDARD | Use `_archived/` folder, never `__` prefix |
| 7 | **Branch Naming** | STANDARD | Always use format `feature/{{TASK_ID}}-description-in-kebab-case` |
| 8 | **Critical Config** | STANDARD | Never modify `base-config.yml`, `sprint-config.yml`, or `mjolnir-refactor.yml` without approval |
| 9 | **Pre-Workflow Validation** | BLOCKING | Run `quinotospec-validate --full` before critical workflows |
| 10 | **Backup Pre-Refactor** | BLOCKING | Mandatory backup before `mjolnir-refactor` |
| 11 | **Pre-Apply Syntax** | WARNING | Validate proposal syntax before applying a task |
| 12 | **Archived Files** | BLOCKING | Never modify files in `_archived/` without explicit approval |
| 13 | **Blood-Bond Monitor** | GLOBAL | After `apply`/`fix`/`tiwaz-rune`/`heimdallr`, check inactivity ≥14 days |
| 14 | **TDD Enforcement** | STANDARD | Record RED before production and keep fresh evidence |
| 15 | **Systematic Debugging** | STANDARD | Reproduce, form hypotheses, and demonstrate root cause |
| 16 | **Verify Before Done** | BLOCKING | Require fresh DoD, test, and quality evidence before completion |
| 17 | **Constitutional Compliance** | BLOCKING | Do not activate a constitution with conflicts; its principles are stricter |
| 18 | **Structured Human Approval** | BLOCKING | Require a fresh JSON record scoped to the subject and action |

---

## Project Structure

After running `@quinotospec.discovery`:

```
.your-project/
├── .quinoto-spec/
│   ├── discovery/                    # 8 documentation files
│   │   ├── 01-stack-profile.md
│   │   ├── 02-overview.md
│   │   ├── 03-architecture.md
│   │   ├── 04-endpoints-and-openapi.md
│   │   ├── 05-data-and-services.md
│   │   ├── 06-devops-ci-security.md
│   │   ├── 07-findings-and-recommendations.md
│   │   └── 08-product-and-agreements.md
│   ├── proposals/                    # Technical proposals
│   │   └── 2024-04-15-auth-jwt/
│   │       ├── proposal.md
│   │       ├── user-stories.md
│   │       ├── US-AUTH-a1b2-001_tasks.md
│   │       └── _archived/
│   ├── sprints/                      # Planning
│   │   ├── base-config.yml
│   │   └── sprint-001/
│   │       ├── sprint-config.yml
│   │       ├── sprint-plan.md
│   │       └── proposals/
│   ├── agents/                       # Custom agents
│   ├── docs/                         # Extracted documentation
│   ├── blood-bond/                   # Predictive analysis
│   ├── swarm/                        # Parallel execution
│   ├── tiwaz-rune/                    # Entropy reports
│   ├── scripts/                      # Temp scripts
│   ├── changelog/                     # Auto-generated history (v2)
│   │   ├── YYYY-MM-DD-PREFIX-slug.md
│   │   └── INDEX.md (gitignored)
│   ├── prefix-registry.md            # Prefix registry
│   └── quinoto-spec-changelog.md     # v1 legacy history (optional)
├── src/
├── tests/
├── package.json
└── AGENTS.md
```

### Key Files

| File | Purpose |
|------|---------|
| `01-stack-profile.md` | Detected tech stack |
| `08-product-and-agreements.md` | Team DoR/DoD |
| `prefix-registry.md` | Prefix registry (`AUTH`, `PAY`, `USER`) |
| `proposal.md` | Technical proposal |
| `user-stories.md` | User stories |
| `*_tasks.md` | Technical tasks |

### File Flow

```mermaid
graph LR
    A[Discovery] --> B[Proposal]
    B --> C[User Stories]
    C --> D[Tasks]
    D --> E[Implementation]
    E --> F[Changelog Update]
    F --> G[Archive]
    
    style A fill:#e1f5fe
    style G fill:#f3e5f5
```

---

## Troubleshooting

### Installation Issues

| Issue | Solution |
|-------|----------|
| "Permission denied" | `chmod +x quinotospec-package/install.sh` |
| "Bash not found" | `sudo apt install bash` or `brew install bash` |
| "Git not found" | `sudo apt install git` or `brew install git` |

### Execution Issues

| Issue | Solution |
|-------|----------|
| ".quinoto-spec/discovery/ not found" | Run `@quinotospec.discovery` first |
| "Prefix not registered" | Register with `@quinotospec.create-proposal` |
| "Changelog outdated" | Run `@quinotospec-update-changelog` |
| Workflows not recognized | Reinstall with correct flag (`--opencode`, `--cursor`, `--claude`, `--cline`, `--antigravity`) |

### Diagnostic Commands

```bash
@quinotospec-validate --full                     # Verify system status
@quinotospec-syntax-validate --type all           # Validate file syntax
@quinotospec-stack-detect                        # Detect stack
@quinotospec.status                               # Project dashboard
```

---

## Roadmap

**Possessed Edition (v2.0.0)** — Stable / Production
- ✅ Blood-Bond: Proactive prediction
- ✅ Battle Frenzy: Parallel execution
- ✅ Mjolnir Refactor: Module rewriting
- ✅ Code Review Workflow
- ✅ Sprint Planning
- ✅ Validate / Syntax Validate
- ✅ Refresh Discovery / Dependency Graph
- ✅ Agent Train
- ✅ Create PRD / Create RFC
- ✅ Pre-commit / Release / Init / Retrospective / Health / Cleanup

**Berserker Edition (v2.1.0)** — Completed
- ✅ 9 specialized pre-configured agents
- ✅ 18 governance rules (engineering and human approval gates included)
- ✅ Advanced skills: search, stats, diff, sync
- ✅ Workflows: migrate, backup, export, import
- ✅ Complete test suite with automatic validation
- ✅ Improved install.sh with --verify, --uninstall, --version
- ✅ CI/CD with GitHub Actions
- ✅ Automation scripts
- ✅ Extended documentation (docs/)
- ✅ Example projects (examples/)

**Yggdrasil + Tiwaz Rune (v2.6.0)** — Completed
- ✅ 9 specialized agents (architect, code-reviewer, test-writer, security-auditor, devops-engineer, debugger, refactor-specialist, doc-writer, performance-optimizer)
- ✅ Governance system with 18 rules
- ✅ Testing and CI/CD infrastructure
- ✅ Complete documentation and examples
- ✅ Integration with GitHub Issues and Jira CSV
- ✅ Delta Specs: incremental specifications (ADDED/MODIFIED/REMOVED/RENAMED)
- ✅ Artifact DAG Engine: dependency graph with YAML schema
- ✅ Party Mode: multi-agent roundtable integrated into create-proposal and create-rfc
- ✅ Changelog v2: append-only, individual files, no merge conflicts
- ✅ The Tiwaz Rune: formal entropy analysis (Shannon v2 + proxy v1) with remediation plan
- ✅ Antigravity (AGY) — `.agents` / `~/.gemini/config` + 96 installed skills

**Warband: Hird Edition (v3.5.1)** — Current (beta/RC)
- ✅ **Brainstorm** — pre-proposal ideation mixing PRD+RFC, mandatory Party Mode, discovery+changelog context
- ✅ **Norns** — atomic versioning without drift (syncs manifest, installer, docs, and CHANGELOG)
- ✅ **Huginn & Muninn** — continuous Tiwaz + CI gate S≥0.76
- ✅ **Skald** — living docs, unifies 5 onboard-* + bilingual sync
- ✅ **Jormungandr** — DAG cycle detection (Kahn) in validate --strict
- ✅ **Valkyrie** — triage ranking impact/urgency/risk/debt
- ✅ **Bifrost** — multi-repo federation with git notes
- ✅ **Mimir BM25** — exact `file:line` citation index without external LLM, offline stdlib
- ✅ **Flow / Quick-Dev / Help** — enterprise orchestration, fast track, and contextual navigation

**Next version (v3.6.0)** — Planned

The single source of truth for the v3 plan is [V3_ROADMAP.md](V3_ROADMAP.md): Phase 1 Engineering Fundamentals (bootstrap, TDD, debugging, constitution, worktrees), Phase 2 Extensibility (extensions/presets, dynamic AGENTS.md), Phase 3 Agents (named personalities + TOML config, contextual help), Phase 4 Product (PRFAQ, scale-adaptive router, YAML workflow engine).

---

## License

MIT License. See [LICENSE](LICENSE) for details.

Contributions welcome: [CONTRIBUTING.md](CONTRIBUTING.md)