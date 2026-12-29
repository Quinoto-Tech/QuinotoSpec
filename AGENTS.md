# QuinotoSpec Agent Guide

This is the QuinotoSpec package — a methodology and agent configuration system for AI-assisted development. Agents operate on projects using QuinotoSpec following the "Proposal First" / "Context Slicing" workflow.

## Session Bootstrap

F1.1 installations automatically inject `agent-dist/bootstrap/quinotospec-bootstrap.md` when starting a session in OpenCode, Cursor, and Claude Code. `AGENTS.md` remains as an offline reference and fallback when the IDE does not support hooks.

The Cursor and Claude hook is located at `agent-dist/hooks/session-start.sh`; the OpenCode adapter is `agent-dist/plugins/opencode/quinotospec-plugin.js`. Configuration is validated during installation and the IDE must be restarted after installing. `install.sh` uses staging, an ownership manifest, and automatic rollback; it does not delete foreign files during uninstall.

---

## 1. Build, Lint, and Test Commands

Since this is an **agent configuration package** (not a runtime application), traditional build/test commands do not apply. However, when working on **target projects** that use QuinotoSpec:

### Project Analysis Commands
```bash
# Detect project stack
/quinotospec-stack-detect

# Run full discovery
/quinotospec.discovery

# Validate system state before critical workflows
/quinotospec-validate --full
```

### Syntax Validation
```bash
# Validate all QuinotoSpec files
/quinotospec-syntax-validate --type all

# Validate a specific proposal
/quinotospec-syntax-validate --type proposal --slug <slug-name> --strict
```

### Running Tests on Target Projects
```bash
# Read the stack profile to find the correct test command
cat .quinoto-spec/discovery/01-stack-profile.md

# Common patterns: npm test, pytest, bundle exec rspec, go test ./..., cargo test
```

**Patterns for a single test**: `npm test -- --testPathPattern=filename`, `pytest -k test_name`, `bundle exec rspec spec/path/to/spec.rb`, `go test -run TestName ./...`

### Package/Release Gate
```bash
bash scripts/validate-all.sh --strict
bash scripts/package-release.sh 3.2.0 /tmp/quinotospec-dist
bash scripts/smoke-release.sh /tmp/quinotospec-dist/quinotospec-3.2.0.tar.gz
```

---

## 2. Code Conventions

### Command → Skill Delegation (source of truth)
Commands (`agent-dist/workflows/quinotospec.*.md`, installed as `commands/`) are **delegation stubs**: they do not contain the prompt. Each stub instructs to read the skill paired by file path (`agent-dist/skills/...` in the source repo; `<config-dir>/skills/...` after installation) and apply it verbatim with `$ARGUMENTS`. The **skill is the single source of the prompt**; copies are not synchronized. To generate or verify stubs: `python3 -B scripts/generate-command-stubs.py --root . --check` (or `--write`). `scripts/check-skill-workflow-drift.py` validates this delegation in CI.

### Fundamental Principles
- **Proposal First**: Always create a technical proposal before writing code
- **Context Slicing**: Discovery → Proposal → User Stories → Tasks
- **Never edit specification files manually**: Use skills like `quinotospec-update-changelog`
- **Every agent edit must be recorded**: After any significant change, run `/quinotospec-update-changelog` to document the action in the history

### File Naming Conventions
- **Workflows**: `quinotospec.<workflow-name>.md`
- **Skills**: `quinotospec-<skill-name>/SKILL.md`
- **Rules**: `quinotospec-rules.md`
- **Temporary Scripts**: `.quinoto-spec/scripts/temp_*.{py,sh,js}` (NEVER in the project root)

### Branch Naming Conventions (CRITICAL)
```
feature/{{TASK_ID}}-description-in-kebab-case
bugfix/{{TASK_ID}}-description-in-kebab-case
```
Examples: `feature/TSK-AUTH-a1b2-001-add-login-endpoint`, `bugfix/US-AUTH-a1b2-001-fix-validation`

### Archiving Convention
- Use the `_archived/` folder (NEVER the `__` prefix)
- Structure: `.quinoto-spec/proposals/{SLUG}/_archived/` for files

### Artifact Contract
- Source of truth: `agent-dist/skills/quinotospec-contract/contract.py`.
- Validate before creating, applying, or archiving:
  `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict`
- Canonical IDs: `US-MNEM-suffix-NNN` and `TSK-MNEM-suffix-NNN`.
- Canonical states: `proposed`, `in_progress`, `pending`, `completed`, `blocked`, `cancelled`, `archived`.
- Legacy formats are read via adapters and are not rewritten automatically.
- Changelog v2 is append-only; a reversal adds a `revert` entry.
- Human decisions are recorded in `.quinoto-spec/approvals/` and validated with `agent-dist/skills/quinotospec-rules-enforce/approval_validate.py`; they are not replaced with conversational text or CLI flags.
- Extensions and presets are managed with `quinotospec-extension-manager`; templates are resolved with `quinotospec-template-resolver` in order: overrides → presets → extensions → core.

---

## 3. QuinotoSpec Workflow

### Main Cycle
```
1. Init (/quinotospec.init)                      → Initialize structure (new project)
2. Discovery (/quinotospec.discovery)             → Understand project context
3. Brainstorm (/quinotospec.brainstorm)           → Explore idea (PRD+RFC) with mandatory Party Mode
4. Proposal (/quinotospec.create-proposal)        → Define technical solution
5. User Stories (/quinotospec.create-user-stories) → Break down into value stories
6. Tasks (/quinotospec.create-tasks)              → Convert into atomic tasks
7. Apply (/quinotospec.apply)                     → Implement task
8. Mark Done (/quinotospec-mark-done)             → Update specs and archive
```

Before Apply, run `quinotospec-tdd`; if a test fails, switch to `quinotospec-debug`; before Mark Done, require `quinotospec-verify-before-done`. Record structured evidence in `.quinoto-spec/evidence/{{TASK_ID}}/` and validate each kind with `python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate --kind <kind> --task-id {{TASK_ID}} --require --json`. For a human decision, record `.quinoto-spec/approvals/{{APPROVAL_ID}}.json` and validate `human-approval` with `rules_enforce.py --require-approval --approval-id {{APPROVAL_ID}} --approval-subject {{SUBJECT}} --approval-action {{ACTION}}`; a conversation or CLI flag does not substitute for the record. To isolate work, use `quinotospec-worktree` with `USE_WORKTREE=true` and complete the baseline before RED.

### Complementary Workflows
| Workflow | Purpose |
|----------|---------|
| `/quinotospec.brainstorm` | Pre-proposal brainstorm (PRD+RFC mix). Mandatory Party Mode, uses discovery + changelog as knowledge base |
| `/quinotospec.create-prd` | Product Requirements Document |
| `/quinotospec.create-rfc` | Interactive RFC with proposal seed. Supports `--party` for multi-agent debate |
| `/quinotospec.review` | Review branch/PR against criteria |
| `/quinotospec.review-handoff` | Generate code review guide for the human reviewer when a proposal is completed |
| `/quinotospec.archive` | Archive completed proposals and merge delta specs |
| `/quinotospec.status` | Project dashboard with artifact DAG state |
| `/quinotospec.specs-init` | Initialize specs/ with system requirements |
| `/quinotospec.constitution` | Generate or amend the project constitution |
| `/quinotospec.schema-fork` | Customize the artifact DAG YAML schema |
| `/quinotospec.party-mode` | Multi-agent round table — in-character debate. Also invocable via `--party` in create-proposal and create-rfc |
| `/quinotospec.changelog-view` | View consolidated changelog (v2 + v1) with filters |
| `/quinotospec.status` | Project dashboard |
| `/quinotospec.pre-commit` | Pre-commit check (test + validate + rules) |
| `/quinotospec.release` | Version bump, changelog, tagging |
| `/quinotospec.retrospective` | Retrospective with metrics and patterns |
| `/quinotospec.health` | Detect orphaned files and inconsistencies |
| `/quinotospec.cleanup` | Clean stale branches and temporary scripts |
| `/quinotospec.tiwaz-rune` | Formal entropy analysis (Shannon v2 + v1 proxies) with remediation plan |
| `/quinotospec.fix` | Resolve bugs and minor fixes without a formal proposal — fast, documented, with tests |
| `/quinotospec.heimdallr` | Exhaustive threat analysis (STRIDE) and risk assessment (DREAD) |
| `/quinotospec.battle-frenzy` | Parallel execution of multiple agents for massive tasks |
| `/quinotospec.blood-bond` | Analyzes work patterns and proactively predicts next actions |
| `/quinotospec.mjolnir-refactor` | "Mjolnir" refactor proposal to rewrite modules on demand |
| `/quinotospec.jormungandr` | Cycle detection in artifact DAG and import graph |
| `/quinotospec.valkyrie` | Smart proposal triage (what lives, what dies, what gets archived) |
| `/quinotospec.bifrost` | Multi-repo federation with federated schema and git notes sync |
| `/quinotospec.mimir` | BM25 exact-citation index over discovery/specs/proposals with `file:line` |
| `/quinotospec.norns` | Atomic versioning and semver changelog without drift |
| `/quinotospec.huginn-muninn` | Continuous observability of entropy and drift (Tiwaz cron) |
| `/quinotospec.skald` | Living docs without duplication — unifies onboard-* and syncs bilingual README |

### Prefix Registry Rule
- Each proposal needs a unique prefix combining a 4-letter mnemonic + a 4-character suffix (e.g., `AUTH-a1b2`)
- Register in `.quinoto-spec/prefix-registry.md`
- NEVER invent prefixes that are not in the registry or that do not follow the idempotency format

### Product Agreement Verification (BLOCKING)
Before `/quinotospec.create-proposal`:
1. Verify `.quinoto-spec/discovery/08-product-and-agreements.md`
2. If it only has placeholders or is empty → STOP and notify the user to complete DoR/DoD

---

## 4. Error Handling

- **Missing task file** → notify the user and stop
- **Task ID not found** → report error with suggestions
- **Workflow interruptions** → save `last_step_completed` in YAML to resume
- **Validation failures** → use `/quinotospec-validate --strict` to block

---

## 5. QuinotoSpec File Locations

Once `/quinotospec.discovery` has been executed, the 8 files in `.quinoto-spec/discovery/` comprehensively document the nature of the project: technology stack, architecture, endpoints, data models, DevOps practices, technical debt, and product agreements. These files constitute the authoritative source of context for any agent before proposing or implementing changes.

```
.quinoto-spec/
├── discovery/                    # 8 project specification files
│   ├── 01-stack-profile.md       # Technology stack, frameworks, test runners
│   ├── 02-overview.md            # Executive summary, folder structure
│   ├── 03-architecture.md       # Architecture diagram, design patterns
│   ├── 04-endpoints-and-openapi.md  # REST/GraphQL endpoints, OpenAPI spec
│   ├── 05-data-and-services.md   # Data models, external services
│   ├── 06-devops-ci-security.md  # CI/CD, dependency auditing, security
│   ├── 07-findings-and-recommendations.md  # Technical debt, vulnerabilities
│   └── 08-product-and-agreements.md  # DoR/DoD, product vision
├── proposals/{DATE}-{slug}/       # Technical proposals
│   ├── proposal.md
│   ├── user-stories.md
│   ├── {US_ID}_tasks.md
│   └── _archived/
├── prefix-registry.md            # Prefix tracking
├── changelog/                    # Auto-generated history (v2: individual files)
│   ├── YYYY-MM-DD-PREFIX-slug.md
│   └── INDEX.md                  # Table of contents (gitignored, regenerable)
├── quinoto-spec-changelog.md     # Legacy v1 history (optional, backward compat)
├── scripts/                      # Temporary scripts (temp_*.py, etc.)
└── sprints/                      # Sprint planning
```

---

## 6. Changelog Management (CRITICAL)

QuinotoSpec supports two changelog formats:

### v2 Format (recommended, default)
Each entry is a separate file at `.quinoto-spec/changelog/YYYY-MM-DD-PREFIX-SLUG.md`:
- **Append-Only**: never generates merge conflicts in multi-agent teams
- **INDEX.md** is regenerated automatically (gitignored, never committed)
- Consolidated view with `/quinotospec.changelog-view`

### v1 Format (legacy)
Single file `.quinoto-spec/quinoto-spec-changelog.md`:
- Entries ordered newest-first manually
- Used for backward compatibility with pre-v2.5.0 projects

### Shared Rules
- **NEVER edit changelog files manually**
- Always use the `quinotospec-update-changelog` skill (auto-detects format)
- To view history: `/quinotospec.changelog-view`

### Entry Format (both formats)
```markdown
## [Date: YYYY-MM-DD] - [Action Title]
### Summary
- detail 1
- detail 2
**Time Saved**: ~{Human Time} (AI: {AI Time} vs Human: {Human Time})
```

---

## 7. Configuration Files Requiring Approval

The following files require **explicit user approval** before modification:
- `.quinoto-spec/sprints/base-config.yml`
- `.quinoto-spec/sprints/sprint-{ID}/sprint-config.yml`
- `.quinoto-spec/*/mjolnir-refactor.yml`

---

## 8. Skills Reference

### Basic Skills
| Skill | Purpose |
|-------|---------|
| `quinotospec-stack-detect` | Identify technology stack from configuration files |
| `quinotospec-validate` | Pre-flight checks for critical workflows |
| `quinotospec-syntax-validate` | Validate spec file structure |
| `quinotospec-contract` | Canonical contract and artifact parser |
| `quinotospec-update-changelog` | Write to changelog |
| `quinotospec-entropy-calculator` | Calculate entropy metrics (Shannon v2 + v1 proxies) for Tiwaz Rune |
| `quinotospec-mark-done` | Complete tasks and archive |
| `quinotospec-generate-github-branch` | Create branches with correct names |
| `quinotospec-file-creation` | Standardize file and temporary script creation |
| `quinotospec-rollback` | Undo changes from failed workflows |
| `quinotospec-backup` | Create, verify, and restore SHA-256 backups with secure staging |

### Engineering Discipline Skills
| Skill | Purpose |
|-------|---------|
| `quinotospec-tdd` | RED-GREEN-REFACTOR before production code |
| `quinotospec-debug` | Reproduction, hypothesis, and root cause before fixes |
| `quinotospec-verify-before-done` | Fresh evidence before changing states |
| `quinotospec-constitution` | Project principles, gates, and amendments |
| `quinotospec-receive-review` | Verify feedback, avoid performative agreement, and apply YAGNI |
| `quinotospec-worktree` | Isolate Apply in a Git worktree with baseline and secure permissions |

### Governance Skills
| Skill | Purpose |
|-------|---------|
| `quinotospec-rules-enforce` | Block workflows that violate rules; read-only dispatcher for observable checks |
| `quinotospec-metrics` | Compliance and productivity metrics |

### Blood-Bond Skills
| Skill | Purpose |
|-------|---------|
| `quinotospec-blood-bond-analyzer` | Analyze developer historical patterns |
| `quinotospec-blood-bond-monitor` | Detect inactivity and activate prediction |
| `quinotospec-blood-bond-predictor` | Generate proactive predictions |

### Swarm Skills (Battle Frenzy)
| Skill | Purpose |
|-------|---------|
| `quinotospec-swarm-executor` | Execute multiple subagents in parallel |
| `quinotospec-swarm-task-splitter` | Split massive tasks into parallelizable chunks |

### Specs and Artifact Skills
| Skill | Purpose |
|-------|---------|
| `quinotospec-artifact-engine` | Compute artifact DAG state (done/ready/blocked) |
| `quinotospec-party-orchestrator` | Orchestrate multi-agent round tables |

### Onboarding Skills
| Skill | Purpose |
|-------|---------|
| `quinotospec-onboard-developer` | Developer-oriented onboarding |
| `quinotospec-onboard-product` | Product/business-oriented onboarding |
| `quinotospec-onboard-support` | Support/help desk-oriented onboarding |
| `quinotospec-onboard-general` | Onboarding with a balanced view |
| `quinotospec-onboard-simple` | Onboarding in simple language without jargon |

### Extension Skills
| Skill | Purpose |
|-------|---------|
| `quinotospec-extension-manager` | Manage extensions and local presets |
| `quinotospec-template-resolver` | Resolve templates across four layers |
| `quinotospec-update-agents` | Regenerate `AGENTS.md` from `config.yaml` |
| `quinotospec-pre-commit` | Pre-commit check (test + validate + rules) |
| `quinotospec-suggest-next` | Suggest the next task to execute |
| `quinotospec-conflict-detector` | Detect conflicts between active proposals |
| `quinotospec-estimate` | Estimate proposal complexity |

### Norse Skills (v3.2.0 — Hird Edition)
| Skill | Purpose |
|-------|---------|
| `quinotospec-norns` | Atomic versioning and semver changelog without drift |
| `quinotospec-huginn-muninn` | Continuous observability of entropy and drift (cron + alerting) |
| `quinotospec-skald` | Living docs without duplication, bilingual README sync |
| `quinotospec-jormungandr` | Cycle detection in artifact DAG and import graph |
| `quinotospec-valkyrie` | Smart proposal triage (impact/urgency/risk/debt) |
| `quinotospec-bifrost` | Multi-repo federation with git notes and federated status |
| `quinotospec-mimir` | BM25 exact-citation index with `file:line` references, offline stdlib |

---

## Agents and Models

The 9 built-in personas live in `agent-dist/agents/` and declare an advisory `model_suggestion` in frontmatter (mirrored in `agent-dist/config/agent-defaults.toml` and overridable via `.quinoto-spec/agent-team.toml` / `agent-personal.toml`):

| Persona | Agent ID | Suggested Model | Role Focus |
|---------|----------|-----------------|------------|
| Alba | `architect` | `opencode-go/glm-5.4` | System design, architecture patterns, trade-offs |
| Lucas | `code-reviewer` | `opencode-go/mimo-v2.6-pro` | Code quality, review, security smells |
| Daniel | `debugger` | `opencode-go/deepseek-v4-pro` | Bug hunting, root cause analysis, logs |
| Eva | `devops-engineer` | `opencode-go/gpt-5.6-luna` | CI/CD, IaC, deployment automation |
| Mateo | `doc-writer` | `opencode-go/claude-haiku-5-5` | Technical docs, API docs, READMEs |
| Nora | `performance-optimizer` | `opencode-go/minimax-m4` | Profiling, bottlenecks, benchmarks |
| Raul | `refactor-specialist` | `opencode-go/kimi-k3.1-pro` | Large refactors, legacy modernization |
| Sofia | `security-auditor` | `opencode-go/subq-savant-1.5` | STRIDE/DREAD, long-context threat analysis |
| Victor | `test-writer` | `opencode-go/mimo-v2.6-flash` | Fast, low-cost test generation |

- `model_suggestion` does **not** force OpenCode's runtime model; to pin one, set `model: provider/model` in the agent's frontmatter or `agents.<id>.model` (`agent.<id>.model` in v1) in `opencode.json`.
- Zero-cost alternatives on the `opencode` provider: `opencode/big-pickle`, `opencode/mimo-v2.6-flash-free`, `opencode/deepseek-v4.1-flash-free`, `opencode/hy4-flash-free`.
- Always verify current model IDs with `opencode models` before suggesting or pinning a model.

## 9. Discovery Freshness

- Discovery files older than **30 days** generate a warning
- Use `/quinotospec.refresh-discovery` to update stale discovery
- Always verify the discovery date before creating proposals
