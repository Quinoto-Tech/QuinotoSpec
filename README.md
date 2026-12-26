# QuinotoSpec: Hird Edition

<div align="center">

![Version](https://img.shields.io/badge/version-3.4.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![IDEs](https://img.shields.io/badge/IDEs-OpenCode%20%7C%20Cursor%20%7C%20Claude%20%7C%20Cline%20%7C%20Antigravity-orange)
![Workflows](https://img.shields.io/badge/workflows-49-purple)
![Skills](https://img.shields.io/badge/skills-95-purple)
![Rules](https://img.shields.io/badge/rules-18-red)
![Bash](https://img.shields.io/badge/bash-4.0%2B-yellow)

**STATUS: BETA / RELEASE CANDIDATE (HIRD EDITION; GATE 0 + F3.2 + F3.3)**

Methodology and agent configuration system for AI-assisted development.
"Proposal First" / "Context Slicing" workflow to maximize accuracy and minimize hallucinations.

<img src="docs/assets/tiwaz.png" alt="QuinotoSpec v3.4.0 — Warband: Hird Edition" width="800" />

<br/>

<img src="docs/assets/tiwaz_rune.png" alt="The Tiwaz Rune — Entropy Analysis" width="400" />

**Hird Edition** - The tree that connects the 9 realms of AI-assisted development. Now with **The Tiwaz Rune**: formal entropy analysis of code.

</div>

## Maturity Status (Gate 0 + F3.2 + F3.3)

Version 3.4.0 is released as the **beta / release candidate** of Hird Edition. The Proposal First and Context Slicing methodology is the foundation of the product, but some capabilities still depend on agent instructions or partial validators. F1.1–F1.7 add bootstrap, engineering discipline with evidence validation, constitution, verifiable feedback reception, and optional worktree isolation; Gate 0 incorporates a read-only dispatcher, validated technical evidence, verifiable backups, and structured human approvals. F2.3 and F2.4 add local extensions/presets, template resolution, and dynamic generation of `AGENTS.md`; F3.2 integrates Party Mode into bootstrap and F3.3 adds native support for OpenCode v2; known limitations are preserved below.

| Surface | Status | Known Limitation |
|---------|--------|------------------|
| Main Discovery → Apply Flow | Beta | Requires a single artifact contract and executable gates |
| Delta specs and DAG | Beta | Parser coverage and merge still incomplete |
| Changelog v2 | Beta | Some consumers still require v1 adaptation |
| Rules and validation | Beta | Read-only dispatcher covers observable checks and structured human approvals; actual execution remains deferred |
| Extensions and presets | Beta | Local sources only; no remote download, package signing, or automatic hooks |
| Dynamic AGENTS | Beta | `config.yaml` is the source of truth and the installer requires restarting the IDE |
| Party Mode | Experimental | The roundtable and subagents depend on IDE tools |
| Backup engine | Beta | SHA-256 backups and transactional restore; disaster recovery is out of scope |
| Human decisions | Beta | JSON records require subject/action scope; identity proof is out of scope for the package |
| TDD/debug/verify discipline | Beta | Fresh records are validated; actual execution and human decisions remain with the agent |
| Worktrees | Prompt-only | Isolation depends on native tools or Git and agent verifications |
| Bootstrap and session hooks | Beta | OpenCode, Cursor, and Claude Code require restarting the IDE after installation |
| Nordic Helpers | Experimental | Huginn & Muninn, Skald, and Norns require full implementation |
| Installer, backup, and Git operations | Beta | Installer with staging, ownership manifest, and rollback; multi-repo disaster recovery is out of scope |

The full maturity matrix is in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and the artifact contract is in [`docs/ARTIFACT-CONTRACT.md`](docs/ARTIFACT-CONTRACT.md). F1.1–F1.7, F2.3–F2.5, F3.2, and F3.3 are the approved exceptions to the freeze: bootstrap, engineering discipline, constitution, feedback reception, worktrees, local extensibility, Party Mode bootstrap, and native support for OpenCode v2; F3.1 and F3.5 remain planned.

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

### Try it in 5 minutes (without installing anything)

The repo includes a playground with the pipeline already generated — discovery (8 files), proposal, stories, tasks, and changelog:

```bash
cd examples/python-fastapi
pip install -r requirements.txt && pytest -v          # green suite
cat .quinoto-spec/proposals/users-api/proposal.md    # what a proposal looks like
cat .quinoto-spec/changelog/*.md                     # what the delivery log looks like
```

Guided tour in [`examples/README.md`](examples/README.md).

### Not every change deserves the full pipeline

The barrier is proportional to the change, not to the ritual:

- **Quick Fix** (typo, config, one file): `@quinotospec.fix`
- **Simple** (2-3 files, one service): `@quinotospec.quick-dev` — lightweight tech-spec + TDD, no user stories
- **Complex / Enterprise**: discovery → proposal → stories → tasks (`@quinotospec.create-proposal`)

## Table of Contents

- [The Problem](#the-problem)
- [Maturity Status (Gate 0 + F3.2 + F3.3)](#maturity-status-gate-0--f32--f33)
- [Use Cases](#use-cases)
- [Why QuinotoSpec](#why-quinotospec)
- [Installation](#installation)
- [Philosophy](#philosophy-proposal-first--context-slicing)
- [Workflow](#workflow)
  - [1. Discovery](#1-discovery)
  - [2. Technical Proposal](#2-create-technical-proposal)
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
|---------|--------------|---------|
| **Cascading hallucinations** | The agent has no context to draw from and "invents" design decisions | Code is implemented that doesn't solve the real problem |
| **Context overflow** | The entire project is loaded into the prompt, but the agent can't distinguish relevant from peripheral | Wasted tokens, vague responses, inconsistencies |
| **Changes without traceability** | Nobody knows what the agent decided, why, or what it affected | Invisible technical debt that grows with each iteration |
| **Silent overwriting** | The agent rewrites entire files without preserving previous work | User stories, tasks, and product agreements are lost |
| **Blind onboarding** | Each session starts from scratch, with no memory of the project | Repeated errors, inconsistent features, frustration |

The result: broken promises, refactors that make things worse, and teams that distrust the agent because "it doesn't follow what it's asked to do."

The root cause is not the model — it's the **absence of a structured contract** between human and agent.

---

## Use Cases

### New AI project from day one

You're starting a project and want the agent to build on solid foundations from the first line of code. Run `@quinotospec.discovery`, the agent maps the stack and generates the 8 context files. From there, every proposal, story, and task starts from a documented and verifiable base — not assumptions.

### Project from scratch with automatic scaffold

The directory is empty — not a single line of code. Run `@quinotospec.init`, the agent detects there's no project and launches an interactive wizard: language? framework? testing? database? You choose Python + FastAPI + Poetry + pytest + SQLite. The agent runs `poetry new`, installs dependencies, creates `.gitignore`, `README.md`, and the `.quinoto-spec/` structure. It also accepts `--stack python:fastapi:poetry:pytest:sqlite` to go direct without the wizard.

### Bringing a developer onto the project

A new team member needs to understand the codebase quickly. `@quinotospec.onboard developer` generates a technical onboarding document: architecture, endpoints, technical debt, conventions. The developer productive in hours, not weeks.

### Migration or refactor of critical modules

You have a module with high technical debt that needs rewriting. Instead of asking the agent "refactor this" and crossing your fingers, you create a proposal with `@quinotospec.create-proposal`, break it down into user stories, generate atomic tasks, and the agent executes them one by one with precise context. If something fails, there's rollback and changelog.

### Multi-service project with cross-dependencies

Your project has 3 services that communicate with each other. The global context is huge and confusing. `@quinotospec.stack-discovery` consolidates the discovery of all services, and `@quinotospec.dependency-graph` maps inter-service dependencies. The agent operates with clarity on what each change affects.

### Sprint with multiple parallel tasks

You have 15 tasks that need to progress in parallel. `@quinotospec.battle-frenzy` launches subagents in parallel, each with its isolated context. `Blood-Bond` analyzes your work patterns and predicts which task you should tackle next.

### Auditing what the agent did

You need to know what changed, why, and whether it meets acceptance criteria. `@quinotospec.review` reviews branch/PR against user stories. `@quinotospec-metrics` calculates compliance. The changelog is updated automatically — it's never edited manually.

---

## Why QuinotoSpec

### Proposal First, not Prompt First

Most AI workflows follow the "ask, wait, verify" pattern. QuinotoSpec reverses the order: **first you define what you want (proposal), then you execute**. This eliminates the main source of errors — ambiguity of the initial prompt.

### Context Slicing, not Context Dumping

Instead of loading the entire project into every model call, QuinotoSpec refines context progressively:

```
Discovery (global) → Proposal (initiative) → Delta Specs (incremental) → User History (value) → Task (atomic)
```

At each step, the agent receives **less context but more precise**. Fewer tokens, less noise, fewer hallucinations.

### Delta Specs: Incremental Specifications

QuinotoSpec uses **delta specs** to describe changes to the system. Instead of rewriting the complete specification each time:

- **ADDED**: New requirements that are added
- **MODIFIED**: Existing requirements that change (with `Was:` and `Reason:`)
- **REMOVED**: Requirements that are removed (with `Reason:` and `Migration:`)
- **RENAMED**: Renamed requirements

When archiving a proposal, the **merge engine** applies the deltas to `specs/` — the canonical source of truth of the system, organized by domain/service. This makes QuinotoSpec work equally well in greenfield and brownfield.

### Traceability by design

Every change is recorded in an immutable changelog (rule #1: never edit manually). Every task has an ID with a registered prefix. Every proposal is archived when completed. There are no ghost changess.

### Governance, not just execution

QuinotoSpec is not a prompt file — it's a **rule system**. 18 strict rules that the agent must comply with, verifiable with `@quinotospec-validate` and `/quinotospec-rules-enforce`. If a product agreement is empty, the workflow is blocked. If a prefix is not registered, it doesn't proceed.

### Works with your agent, not instead of your agent

QuinotoSpec is installed in your IDE (Cursor, OpenCode, Claude Code, Cline, or generic) and operates on your project. It's not a SaaS, it's not a wrapper — it's configuration + methodology + rules that transform how your agent works.

---

## Installation

```bash
# Clone and grant permissions
chmod +x quinotospec-package/install.sh

# Run (interactive mode)
./quinotospec-package/install.sh

# Global installation (in ~/.config/)
./quinotospec-package/install.sh --opencode --global
```

The installer asks for the destination path and IDE:

| Flag | IDE | Destination |
|------|-----|-------------|
| `--opencode` | OpenCode | `.opencode/` or `~/.config/opencode/` (global) |
| `--cursor` | Cursor | `.cursor/` or `~/.cursor/` (global) |
| `--claude` | Claude Code | `.claude/` or `~/.claude/` (global) |
| `--cline` | Cline | `.cline/` or `~/.config/cline/` (global) |
| `--antigravity` | Antigravity (AGY) | `.agents/` or `~/.gemini/config/` (global) |
| `--global`, `--root` | - | Installs in `~/.config/`, `~/.cursor/`, `~/.claude/`, or `~/.gemini/config/` ignoring the project directory |
| `--opencode-major` | - | Forces OpenCode major version (1 or 2) instead of auto-detecting |
| (default) | Generic | `.agent/` |

OpenCode: `--opencode` automatically detects v1 vs v2 (`opencode --version`). Use `--opencode-major 2` to force v2 if the binary is not in PATH. The v1 path (`plugins/opencode/quinotospec-plugin.js`) is **legacy**: it's only installed with OpenCode 1.x and doesn't receive new features; v2 is the recommended path.

Each installation is prepared in staging, verified, and then confirmed with a manifest `.quinoto-spec/ownership.json`. If a stage fails, `install.sh` restores the configuration and `AGENTS.md`; uninstall only removes intact managed files and preserves foreign files. Legacy installations without manifest require manual migration.

Maintainers validate the artifact with `bash scripts/package-release.sh <VERSION> <OUTPUT_DIR>` and `bash scripts/smoke-release.sh <ARCHIVE>`; the smoke test installs and uninstalls from the extracted tarball.

After installing, restart the IDE to load the bootstrap and session hooks.

### Global Installation

To install once and make it available across all your projects:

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

This creates the configuration in `~/.config/opencode/`, `~/.cursor/`, `~/.claude/`, or `~/.gemini/config/` depending on the IDE.

### Dependencies

| Dependency | Required | Purpose |
|------------|----------|---------|
| Bash 4.0+ | Yes | Run installer |
| Git | Yes | Version control |
| Python 3.8+ | Yes | Contract parser and deterministic validators |

---

## Philosophy: "Proposal First" & "Context Slicing"

1. **Proposal First**: Before writing code, write a proposal. Avoids spaghetti code and ensures approved design.

2. **Context Slicing**: Context is refined progressively:
   - **Discovery** → Global Context (the entire project)
   - **Proposal** → Initiative Context (only what's relevant)
   - **User Histories** → Value Context (what and for whom)
   - **Task** → Atomic Context (precise instructions)

---

## Workflow

```
Discovery → Proposal → User Stories → Tasks → Implementation → Changelog → Archive
```

### 1. Discovery

Generates documentation of the current state of the project.

```bash
@quinotospec.discovery                          # Full discovery (8 files)
@quinotospec-stack-detect                       # Detect technology stack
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
@quinotospec.create-tasks --slug {SLUG} --single {US_ID}  # One story
```

**Output**: `.quinoto-spec/proposals/{slug}/{US_ID}_tasks.md`

### 5. Implementation (Apply)

Executes tasks one by one.

```bash
@quinotospec.apply --task-id {TASK_ID}
@quinotospec.apply --task-id {TASK_ID} --worktree
```

Actions: Reads context → Confirms branch and worktree → Isolates and executes baseline → Implements → Runs tests → Updates changelog → Suggests next task.

---

## Workflows

| Workflow | Command | Description |
|----------|---------|-------------|
| **Discovery** | `@quinotospec.discovery` | Generates 8 project documentation files |
| **Stack Detect** | `@quinotospec-stack-detect` | Identifies technology stack (languages, frameworks, tests) |
| **Stack Discovery** | `@quinotospec.stack-discovery` | Consolidated discovery for multi-service projects |
| **Refresh Discovery** | `@quinotospec.refresh-discovery` | Updates only affected discovery files |
| **Create Proposal** | `@quinotospec.create-proposal` | Creates technical proposal with unique and idempotent prefix |
| **Create PRD** | `@quinotospec.create-prd` | Creates a Product Requirements Document |
| **Create RFC** | `@quinotospec.create-rfc` | Creates an interactive RFC with proposal seed (compatible with create-tasks) |
| **Create User Stories** | `@quinotospec.create-user-stories` | Generates user stories from proposal |
| **Create Tasks** | `@quinotospec.create-tasks` | Generates technical tasks from user stories |
| **Apply** | `@quinotospec.apply` | Implements a specific technical task |
| **Review** | `@quinotospec.review` | Reviews branch/PR against acceptance criteria |
| **Review Handoff** | `@quinotospec.review-handoff` | Generates the code review guide for the human reviewer when a proposal is completed |
| **Archive** | `@quinotospec.archive` | Archives completed proposals, stories, or tasks |
| **Status** | `@quinotospec.status` | Project status dashboard |
| **Onboard** | `@quinotospec.onboard` | Generates role-based onboarding document |
| **Agent Train** | `@quinotospec.agent-train` | Creates custom agents with model suggestions |
| **Blood-Bond** | `@quinotospec.blood-bond` | Proactive prediction based on work patterns |
| **Battle Frenzy** | `@quinotospec.battle-frenzy` | Parallel execution of multiple massive tasks |
| **Mjolnir Refactor** | `@quinotospec.mjolnir-refactor` | Aggressive rewriting of modules with high technical debt |
| **Dependency Graph** | `@quinotospec.dependency-graph` | Inter-service dependency map and contract drift |
| **Distribute** | `@quinotospec.distribute` | Distributes artifacts to microservices |
| **Sprint Init** | `@quinotospec.sprints.init` | Initializes sprint structure |
| **Sprint Create** | `@quinotospec.sprint.create` | Creates a new sprint with configuration |
| **Sprint Plan** | `@quinotospec.sprint.plan` | Generates optimal sprint plan |
| **Heimdallr** | `@quinotospec.heimdallr` | STRIDE + DREAD threat analysis with mitigations |
| **Tiwaz Rune** | `@quinotospec.tiwaz-rune` | Formal entropy analysis (Shannon v2 + v1 proxies) with remediation plan |
| **Fix** | `@quinotospec.fix` | Resolves bugs and minor fixes without formal proposal — fast, documented, with tests |
| **Help** | `@quinotospec.help` | Inspects `.quinoto-spec/` and recommends the exact next command |
| **UI** | `@quinotospec.ui` | Local read-only web dashboard: proposals, tasks, changelog, discovery, and constitution *(in development)* |
| **Review visual** | `@quinotospec.review --playwright` | Reviews proposal render with Playwright; offers to install the app or configure MCP *(experimental)* — see [docs/PLAYWRIGHT-REVIEW.md](docs/PLAYWRIGHT-REVIEW.md) |
| **Quick Dev** | `@quinotospec.quick-dev` | Fast track for Simple changes: lightweight tech-spec + TDD without user stories |
| **Flow** | `@quinotospec.flow` | Enterprise orchestrator: full SDLC with constitution gates, compliance, and human approval |
| **Agent Config** | `@quinotospec.agent-config` | Configures agents with 3-layer merge (defaults → team → personal) |
| **Pre-commit** | `@quinotospec.pre-commit` | Quick pre-commit check (tests + validate + rules) |
| **Release** | `@quinotospec.release` | Automates version bump, changelog consolidation, and tagging |
| **Init** | `@quinotospec.init` | Initializes `.quinoto-spec/` structure from scratch. If the project is empty, offers an interactive wizard to generate scaffold with the desired stack |
| **Specs Init** | `@quinotospec.specs-init` | Initializes `specs/` with requirements from discovery or existing proposals |
| **Schema Fork** | `@quinotospec.schema-fork` | Creates custom YAML schema of the artifact DAG |
| **Party Mode** | `@quinotospec.party-mode` | Multi-agent roundtable — in-character debate between specialized agents |
| **Changelog View** | `@quinotospec.changelog-view` | View consolidated changelog (v2 + v1) with filters |
| **Retrospective** | `@quinotospec.retrospective` | Retrospective with metrics and patterns of completed proposals |
| **Health** | `@quinotospec.health` | Detects orphan files and inconsistencies in `.quinoto-spec/` |
| **Cleanup** | `@quinotospec.cleanup` | Cleans stale branches, temporary scripts, and inactive proposals |

### Special Workflow Details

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

Suggests models and agent type based on project analysis:

| Complexity | Suggested Model |
|------------|-----------------|
| Low | `opencode/big-pickle` |
| Medium | `opencode-go/mimo-v2-pro` |
| High | `opencode-go/mimo-v2-pro` |
| Multimodal | `opencode-go/mimo-v2-omni` |

```bash
@quinotospec.agent-train --suggest               # Automatic suggestions
@quinotospec.agent-train --model opencode-go/mimo-v2-pro --type subagent
```

#### Battle Frenzy (Swarm Mode)

Executes multiple subagents in parallel for massive tasks.

```bash
@quinotospec.battle-frenzy "Migrate 10 endpoints to v2"
@quinotospec.battle-frenzy --dry-run "Create tests for multiple modules"
```

#### Party Mode (Multi-Agent Roundtable)

Gathers specialized agents in a roundtable to discuss, debate, and collaborate in character.

```bash
# Independent roundtable
@quinotospec.party-mode "Monolith or microservices for the payment module?"
@quinotospec.party-mode "Review API security" --agents security-auditor,architect

# Integrated into proposals — the council debates before drafting
@quinotospec.create-proposal "Refactor authentication layer" --party
@quinotospec.create-proposal "New notification system" --party architect,test-writer

# Integrated into RFCs — the council debates context and proposal
@quinotospec.create-rfc "Feature flags in staging" --party
```

#### Elephant-Goldfish (Review with clean context)

Inspired by Google's *Elephant-Goldfish* model, it separates two roles to avoid the bias of an agent that writes and reviews in the same thread:

- **Elephant**: deep context, explores and drafts (proposal, tech-spec, or fix).
- **Goldfish**: reviewers with **isolated context** (fresh subagents) that audit without the previous conversation.
- **Human**: decides trade-offs and approves.

Unlike `--party` (shared context, seeks consensus), `--goldfish` isolates context and seeks **blind spots**.

```bash
# Reviewing a proposal/tech-spec with fresh eyes
@quinotospec.create-proposal "Add webhooks" --goldfish

# Brief shootdown + subsequent audit
@quinotospec.create-proposal "Redesign payments" --party --goldfish

# Code review with Goldfish (in addition to the checklist)
@quinotospec.review TASK_ID=TSK-AUTH-001 BRANCH_NAME=feature/TSK-AUTH-001 --goldfish

# Fix: ambiguous root cause and/or diff audit
@quinotospec.fix --party "Intermittent bug in the scheduler"
@quinotospec.fix --goldfish "Race condition in payments"

# Quick Dev: focus and change audit
@quinotospec.quick-dev --party "Choose caching strategy"
@quinotospec.quick-dev --goldfish "Minor parser refactor"
```

**Optional flags (disabled by default, same as `--party`):**

| Command | `--party` | `--goldfish` | Effect of `--goldfish` |
|---------|-----------|--------------|------------------------|
| `create-proposal` | Prior debate | Multi-lens shootdown | `concepts_brief.md` with GO/PIVOT/KILL verdict |
| `review` | — | Isolated review | `.quinoto-spec/reviews/<TASK_ID>-goldfish.md` |
| `fix` | Root cause / focus | Diff audit | `.quinoto-spec/reviews/<fix>-goldfish.md` |
| `quick-dev` | Tech-spec focus | Change audit | `.quinoto-spec/reviews/<slug>-goldfish.md` |

**Interaction rules:**

- If `--party` and `--goldfish` are passed together, execute **`--party` first** (enriches) and **then `--goldfish`** (audits). Never in parallel.
- `--goldfish` requires fresh subagents. If the IDE cannot create them, that layer alone is skipped (in `fix`/`quick-dev`) or the Goldfish layer stops (in `review`); it is not simulated.
- Both are optional when creating or reviewing: without flags, the base flow doesn't change. The exception is closing (see **Goldfish gate** below).

**Goldfish gate (mandatory before completing a task):**

Although `--goldfish` is optional when creating or reviewing, closing a task requires a pass with clean context: a subagent reads **only** the proposal and the tasks and explains the scope, out of scope, and the criterion that proves it. If it cannot, the gap is in the document and is corrected there, not by responding for the reviewer. The result is recorded in `.quinoto-spec/evidence/<TASK_ID>/goldfish.json` and validated as evidence, so `quinotospec-mark-done` cannot complete without it.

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
@quinotospec.onboard product      # Product/business focus
@quinotospec.onboard support      # Support/help desk focus
@quinotospec.onboard general      # Balanced view
@quinotospec.onboard simple       # Simple language, no jargon
```

#### Heimdallr (Threat Analysis)

<div align="center">
  <img src="docs/assets/Heimdallr.png" alt="Heimdallr" width="400" />
</div>

Executes an exhaustive security analysis using STRIDE + DREAD methodology.

```bash
@quinotospec.heimdallr --system "System description"
```

**Output:**
- Prioritized risk matrix (DREAD)
- Identification of critical assets and trust boundaries
- Detail of critical threats with actionable mitigations
- Report saved in `.quinoto-spec/threat-analysis/`

#### Tiwaz Rune (Entropy Analysis)

<div align="center">
  <img src="docs/assets/tiwaz_rune.png" alt="The Tiwaz Rune" width="400" />
</div>

Executes a formal code entropy analysis using Shannon metrics (v2) and technical debt proxies (v1). Generates a composite score with a prioritized remediation plan.

```bash
@quinotospec.tiwaz-rune                              # Complete analysis (formal + proxy)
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
- Integration with discovery (`07-findings-and-recommendations.md`)
- Critical alerts if `S_final >= 0.76`
- Remediation suggestions (`mjolnir-refactor`, `create-proposal`)

#### Init (Automatic Scaffold)

On an empty project, `@quinotospec.init` detects there's no code and offers an interactive wizard to choose the stack:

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
| **File Creation** | `/quinotospec-file-creation` | Standardizes creation of files and temporary scripts |
| **Stack Detect** | `/quinotospec-stack-detect` | Identifies stack from configuration files |
| **Mark Done** | `/quinotospec-mark-done` | Marks completed tasks and archives artifacts |
| **Update Changelog** | `/quinotospec-update-changelog` | Updates changelog automatically |
| **Entropy Calculator** | `/quinotospec-entropy-calculator` | Calculates entropy metrics (Shannon v2 + v1 proxies) for Tiwaz Rune |
| **Validate** | `/quinotospec-validate` | System checks as precondition for workflows |
| **Artifact Contract** | `/quinotospec-contract` | Canonical contract and parser of proposals, stories, tasks, IDs, and changelog |
| **Constitution** | `/quinotospec.constitution` | Generates and governs verifiable project principles |
| **Backup** | `/quinotospec-backup` | Creates and restores SHA-256 backups with secure staging |

### Engineering Discipline Skills

| Skill | Command | Description |
|-------|---------|-------------|
| **TDD** | `/quinotospec-tdd` | RED-GREEN-REFACTOR before production code |
| **Debug** | `/quinotospec-debug` | Reproduction, hypothesis, and root cause before fixes |
| **Verify Before Done** | `/quinotospec-verify-before-done` | Fresh evidence before changing states |
| **Receive Review** | `/quinotospec-receive-review` | Verifies feedback, avoids performative agreement, and controls YAGNI |
| **Worktree** | `/quinotospec-worktree` | Isolates Apply, verifies paths, and executes a clean baseline |

### Advanced Skills (Governance)

| Skill | Command | Description |
|-------|---------|-------------|
| **Rules Enforce** | `/quinotospec-rules-enforce` | Executes and enforces rules. Modes: `strict` / `warning` |
| **Syntax Validate** | `/quinotospec-syntax-validate` | Validates QuinotoSpec file syntax |
| **Rollback** | `/quinotospec-rollback` | Undoes changes from failed workflows |
| **Metrics** | `/quinotospec-metrics` | Calculates compliance and productivity metrics |

### Blood-Bond Skills

| Skill | Description |
|-------|-------------|
| **Blood-Bond Analyzer** | Analyzes developer's historical patterns |
| **Blood-Bond Monitor** | Detects inactivity and activates proactive prediction |
| **Blood-Bond Predictor** | Generates predictions based on analysis |

### Swarm Skills (Battle Frenzy)

| Skill | Description |
|-------|-------------|
| **Swarm Executor** | Executes multiple subagents in parallel |
| **Swarm Task Splitter** | Splits massive tasks into parallelizable chunks |

### Onboarding Skills

| Skill | Description |
|-------|-------------|
| **Onboard Developer** | Developer-focused onboarding |
| **Onboard Product** | Product/business-focused onboarding |
| **Onboard Support** | Support/help desk-focused onboarding |
| **Onboard General** | Balanced-view onboarding |
| **Onboard Simple** | Simple language onboarding without jargon |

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
| **Flow** | `/quinotospec-flow` | Enterprise orchestrator with constitution gates, compliance, and human approval |
| **Agent Config** | `/quinotospec-agent-config` | 3-layer merge of agent personality and rules |
| **UI** | `/quinotospec-ui` | Local read-only web dashboard over `.quinoto-spec/` (port 8765) *(in development)* |

### Nordic Skills (v3.2.0 — Hird Edition)

| Skill | Command | Description | Saga |
|-------|---------|-------------|------|
| **Norns** | `/quinotospec-norns --to X.Y.Z` | Weavers of Fate — atomic bump without drift (README/ARCH/manifest/validate sync) | Weaves the version in every thread |
| **Huginn & Muninn** | `/quinotospec-huginn-muninn --pr` | Odin's Ravens — Continuous Tiwaz + gate S≥0.76 in CI | They fly and report degradation |
| **Skald** | `/quinotospec-skald --role developer` | The Poet — unifies 5 onboard-* + single-source bilingual README sync | Keeps the sagas |
| **Jormungandr** | `/quinotospec-jormungandr` | World Serpent — detects DAG cycles (Kahn) BLOCKING on --strict | Bites its own tail |
| **Valkyrie** | `/quinotospec-valkyrie` | The Chooser — triage ranking impact/urgency/risk/debt/deps_ready | Chooses who goes to Valhalla |
| **Bifrost** | `/quinotospec-bifrost --sync` | Rainbow Bridge — multi-repo federation with git notes + federated status | Unites Asgard-Midgard |
| **Mimir** | `/quinotospec-mimir "why?" --cite` | Wise Head — exact-cite BM25 index `file:line` without external LLM | Living memory without hallucination |

### Recommended Integration

```bash
python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict
@quinotospec-validate --full                                        # Pre-condition before critical workflows
@quinotospec-syntax-validate --type proposal --slug {SLUG}          # Before applying code
@quinotospec-mark-done --task-id TSK-AUTH-a1b2-001                 # After completing task
@quinotospec.review-handoff 2026-09-24-add-login                  # Code review guide for the human reviewer
@quinotospec-metrics --dashboard                                    # Metrics for retrospectives
```

---

---

## Skills ↔ Workflows Dependency Map

| Workflow | Skills it invokes |
|----------|-------------------|
| **discovery** | `stack-detect`, `update-changelog` |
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

The `quinotospec-update-changelog` skill is the traceability core: 43 of 49 workflows invoke it to document their actions. **Norns** is the versioning core: atomic sync of the 7 version files.

#### Quick tutorial — Nordic

```bash
# 1. Drift-free versioning (Norns)
./scripts/update-version.sh 3.2.0              # atomic sync + CHANGELOG
/quinotospec-norns --to 3.2.0 --dry-run        # preview

# 2. Continuous observability (Huginn & Muninn)
bash agent-dist/skills/quinotospec-huginn-muninn/check.sh --json   # local
# in CI: .github/workflows/huginn-muninn.yml runs on PR + cron 06:00, blocks if S>=0.76

# 3. Living docs (Skald)
/quinotospec-skald --role developer            # generates .quinoto-spec/onboard/developer.md
bash agent-dist/skills/quinotospec-skald/sync-readme.sh --check   # drift README.md vs README_EN.md

# 4. Cycles (Jormungandr)
python3 agent-dist/skills/quinotospec-jormungandr/check.py agent-dist/templates/schema-template.yaml
./scripts/validate-all.sh --strict            # includes Jormungandr as step 5

# 5. Triage (Valkyrie)
/quinotospec-valkyrie                          # ranked table of active proposals
python3 agent-dist/skills/quinotospec-valkyrie/rank.py

# 6. Federation (Bifrost)
/quinotospec-bifrost --init                    # creates federation.yaml
/quinotospec-bifrost --sync                    # git notes + federated status

# 7. Memory (Mimir BM25)
python3 agent-dist/skills/quinotospec-mimir/index.py      # indexes 54 chunks
python3 agent-dist/skills/quinotospec-mimir/search.py "TOTP 2FA"  # cites file:line
```

---

## Rules

QuinotoSpec imposes 18 strict rules (defined in `agent-dist/rules/quinotospec-rules.md`):

| # | Rule | Severity | Description |
|---|------|----------|-------------|
| 1 | **Changelog** | STANDARD | Never edit manually. Always use `quinotospec-update-changelog` |
| 2 | **Prefixes and IDs** | STANDARD | All work must be traced under a unique prefix (MNEMONIC-UUID, e.g. `AUTH-a1b2`) registered in `prefix-registry.md` |
| 3 | **Product Agreements** | BLOCKING | Verify `08-product-and-agreements.md` before creating proposals |
| 4 | **No Overwriting** | STANDARD | Never overwrite `user-stories.md` or `*_tasks.md`. Use smart merge |
| 5 | **Archive Validation** | STANDARD | Verify `Status: Completed` before archiving |
| 6 | **Archiving Convention** | STANDARD | Use `_archived/` folder, never `__` prefix |
| 7 | **Branch Naming** | STANDARD | Always use format `feature/{{TASK_ID}}-description-in-kebab-case` |
| 8 | **Critical Config** | STANDARD | Never modify `base-config.yml`, `sprint-config.yml`, or `mjolnir-refactor.yml` without approval |
| 9 | **Pre-Workflow Validation** | BLOCKING | Run `quinotospec-validate --full` before critical workflows |
| 10 | **Pre-Refactor Backup** | BLOCKING | Mandatory backup before `mjolnir-refactor` |
| 11 | **Pre-Apply Syntax** | WARNING | Validate proposal syntax before applying task |
| 12 | **Archived Files** | BLOCKING | Never modify files in `_archived/` without explicit approval |
| 13 | **Blood-Bond Monitor** | GLOBAL | After `apply`/`fix`/`tiwaz-rune`/`heimdallr`, verify inactivity ≥14 days and remind |
| 14 | **TDD Enforcement** | STANDARD | Record RED before production and save fresh evidence |
| 15 | **Systematic Debugging** | STANDARD | Reproduce, formulate hypothesis, and demonstrate root cause |
| 16 | **Verify Before Done** | BLOCKING | Require fresh DoD evidence, tests, and quality before completing |
| 17 | **Constitutional Compliance** | BLOCKING | Don't activate a constitution with conflicts; its principles are stricter |
| 18 | **Structured Human Approval** | BLOCKING | Require fresh JSON record scoped to subject and action |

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
│   ├── scripts/                      # Temporary scripts
│   ├── changelog/                     # Auto-generated history (v2)
│   │   ├── YYYY-MM-DD-PREFIX-slug.md
│   │   └── INDEX.md (gitignored)
│   ├── prefix-registry.md            # Prefix registry
│   └── quinoto-spec-changelog.md     # Legacy v1 history (optional)
├── src/
├── tests/
├── package.json
└── AGENTS.md
```

### Key Files

| File | Purpose |
|------|---------|
| `01-stack-profile.md` | Detected technology stack |
| `08-product-and-agreements.md` | Team's DoR/DoD |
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

| Problem | Solution |
|---------|----------|
| "Permission denied" | `chmod +x quinotospec-package/install.sh` |
| "Bash not found" | `sudo apt install bash` or `brew install bash` |
| "Git not found" | `sudo apt install git` or `brew install git` |

### Execution Issues

| Problem | Solution |
|---------|----------|
| ".quinoto-spec/discovery/ not found" | Run `@quinotospec.discovery` first |
| "Prefix not registered" | Register with `@quinotospec.create-proposal` |
| "Changelog outdated" | Run `@quinotospec-update-changelog` |
| Workflows not recognized | Reinstall with the correct flag (`--opencode`, `--cursor`, `--claude`, `--cline`, `--antigravity`) |

### Diagnostic Commands

```bash
@quinotospec-validate --full                     # Verify system status
@quinotospec-syntax-validate --type all           # Validate file syntax
@quinotospec-stack-detect                        # Detect stack
@quinotospec.status                              # Project dashboard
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
- ✅ 9 pre-configured specialized agents
- ✅ 12 governance rules (4 new BLOCKING/WARNING)
- ✅ Advanced skills: search, stats, diff, sync
- ✅ Workflows: migrate, backup, export, import
- ✅ Complete test suite with automatic validation
- ✅ Enhanced install.sh with --verify, --uninstall, --version
- ✅ CI/CD with GitHub Actions
- ✅ Automation scripts
- ✅ Extended documentation (docs/)
- ✅ Example projects (examples/)

**Yggdrasil + Tiwaz Rune (v2.6.0)** — Completed
- ✅ 9 specialized agents (architect, code-reviewer, test-writer, security-auditor, devops-engineer, debugger, refactor-specialist, doc-writer, performance-optimizer)
- ✅ Governance system with 18 rules
- ✅ Testing infrastructure and CI/CD
- ✅ Complete documentation and examples
- ✅ Integration with GitHub Issues and Jira CSV
- ✅ Delta Specs: incremental specifications (ADDED/MODIFIED/REMOVED/RENAMED)
- ✅ Artifact DAG Engine: dependency graph with YAML schema
- ✅ Party Mode: multi-agent roundtable integrated into create-proposal and create-rfc
- ✅ Changelog v2: append-only, individual files, no merge conflicts
- ✅ The Tiwaz Rune: formal entropy analysis (Shannon v2 + v1 proxies) with remediation plan
- ✅ Antigravity (AGY) — `.agents` / `~/.gemini/config` support + 94 skills installed

**Warband: Hird Edition (v3.3.0)** — Current (F3.2 + F3.3 beta/RC)
- ✅ **Norns** — drift-free atomic versioning (manifest, installer, docs, and CHANGELOG sync)
- ✅ **Huginn & Muninn** — continuous Tiwaz observability + CI gate S≥0.76
- ✅ **Skald** — living docs, unifies 5 onboard-* + bilingual README sync
- ✅ **Jormungandr** — DAG cycle detection (Kahn) in validate --strict
- ✅ **Valkyrie** — impact/urgency/risk/debt triage ranking
- ✅ **Bifrost** — multi-repo federation with git notes + federated status
- ✅ **Mimir BM25** — exact-cite `file:line` index without external LLM, offline stdlib

**Upcoming versions (v3.4.0)** — Planned

The single source of the v3 plan is [V3_ROADMAP.md](V3_ROADMAP.md): Phase 1 Engineering Foundations (bootstrap, TDD, debugging, constitution, worktrees), Phase 2 Extensibility (extensions/presets, dynamic AGENTS.md), Phase 3 Agents (personalities with names + TOML config, contextual help), Phase 4 Product (PRFAQ, scale-adaptive router, YAML workflow engine).

---

## License

MIT License. See [LICENSE](LICENSE) for details.

Contributions welcome: [CONTRIBUTING.md](CONTRIBUTING.md)
