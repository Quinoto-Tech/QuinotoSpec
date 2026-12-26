---
name: quinotospec-init
description: Initialize the .quinoto-spec/ structure from scratch without running full discovery. Creates directories, template files, and prepares the project to use QuinotoSpec. If the project is empty, offers an interactive wizard to generate a scaffold with the desired tech stack.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.init` command delegates here by file.

Objective: create the base structure of `.quinoto-spec/` in a new project, leaving it ready to run `@quinotospec.discovery` as the next step. It does not run discovery or analyze the code — it only creates the skeleton of directories and minimal files. If the directory is empty (no code or configuration files), the workflow offers to generate a project scaffold.

## Prerequisites

- The working directory will be the project root.
- If `.quinoto-spec/` already exists, the workflow stops unless `--force` is used.

---

### Step 1 — Check current state

1. Check if `.quinoto-spec/` already exists.
2. If it exists and `--force` was NOT used:
   - Stop and show: *"`.quinoto-spec/` already exists. Use `--force` to reinitialize (existing discovery and proposals are preserved)."*
3. If it exists and `--force` was used:
   - Warn that configuration files will be overwritten (not discovery or proposals).
   - Ask for confirmation.

---

### Step 2 — Detect if the project is empty

Check if the directory contains markers of an existing project. A project is considered **existing** if it contains at least one of the following:

- `package.json`, `Cargo.toml`, `pyproject.toml`, `go.mod`, `Gemfile`, `requirements.txt`, `Makefile`, `build.gradle`, `pom.xml`, `Dockerfile`, `docker-compose.yml`, `CMakeLists.txt`, `setup.py`, `setup.cfg`, `mix.exs`
- Directories `src/`, `lib/`, `app/`, `include/`
- Source code files: `*.py`, `*.js`, `*.ts`, `*.go`, `*.rs`, `*.rb`, `*.java`, `*.kt`, `*.cs`, `*.c`, `*.cpp`, `*.h`, `*.ex`, `*.exs`

**If the project is NOT empty:**
- Skip Steps 3 and 4.
- Continue directly at Step 5 (Create directory structure).

**If the project IS empty and `--no-scaffold` was used:**
- Skip Steps 3 and 4.
- Continue directly at Step 5.

**If the project IS empty and `--stack` was used (e.g., `--stack python:fastapi:poetry:pytest:sqlite`):**
- Skip Step 3 (wizard).
- Use the flag values for Step 4 (scaffold).
- Validate that the values are valid for the chosen language. If any value is invalid, ask only that field with the wizard.

**If the project IS empty and neither `--no-scaffold` nor `--stack` was used:**
- Continue to Step 3 (interactive wizard).

---

### Step 3 — Interactive tech stack wizard

Present the questions **one at a time**, blocking until a response is received. Do not advance to the next question without an answer.

---

#### Question 1 — Main language

> **What programming language do you want to use for the project?**
>
> 1. Python
> 2. JavaScript / TypeScript (Node.js)
> 3. Go
> 4. Rust
> 5. Ruby
> 6. Other (specify)

Wait for response. If they choose "Other", ask them to enter the language name manually and continue with free-text questions for the following steps.

---

#### Question 2 — Framework

Show options based on the language chosen in Q1.

**If Python:**
> **What framework do you want to use?**
>
> 1. FastAPI
> 2. Django
> 3. Flask
> 4. Litestar
> 5. None

**If JavaScript / TypeScript:**
> **What framework do you want to use?**
>
> 1. Next.js
> 2. Express
> 3. NestJS
> 4. React (Vite)
> 5. Vue (Vite)
> 6. None

**If Go:**
> **What framework/router do you want to use?**
>
> 1. Chi
> 2. Gin
> 3. Fiber
> 4. Echo
> 5. None (stdlib net/http)

**If Rust:**
> **What framework do you want to use?**
>
> 1. Actix Web
> 2. Axum
> 3. Rocket
> 4. None

**If Ruby:**
> **What framework do you want to use?**
>
> 1. Rails
> 2. Sinatra
> 3. None

**If Other (free text):**
> **What framework do you want to use? (Type the name or "none")**

Wait for response.

---

#### Question 3 — Package manager

Show options based on the language. If the language has a single dominant package manager, use it by default and skip the question.

**If Python:**
> **What package manager do you want to use?**
>
> 1. Poetry
> 2. pip (requirements.txt or pyproject.toml)
> 3. uv

**If JavaScript / TypeScript:**
> **What package manager do you want to use?**
>
> 1. npm
> 2. yarn
> 3. pnpm
> 4. bun

**If Go:** Use `go mod` (by default, do not ask).

**If Rust:** Use `cargo` (by default, do not ask).

**If Ruby:** Use `bundler` (by default, do not ask).

**If Other (free text):**
> **What package manager do you want to use? (Type the name)**

Wait for response.

---

#### Question 4 — Testing framework

Show options based on the language.

**If Python:**
> **What testing framework do you want to use?**
>
> 1. pytest
> 2. unittest
> 3. None

**If JavaScript / TypeScript:**
> **What testing framework do you want to use?**
>
> 1. Jest
> 2. Vitest
> 3. None

**If Go:**
> **What testing framework do you want to use?**
>
> 1. testing (stdlib)
> 2. testify
> 3. None

**If Rust:**
> **What testing framework do you want to use?**
>
> 1. cargo test (stdlib)
> 2. rstest
> 3. None

**If Ruby:**
> **What testing framework do you want to use?**
>
> 1. RSpec
> 2. Minitest
> 3. None

**If Other (free text):**
> **What testing framework do you want to use? (type the name or "none")**

Wait for response.

---

#### Question 5 — Database

> **What database do you want to use? (Optional)**
>
> 1. SQLite
> 2. PostgreSQL
> 3. MySQL
> 4. MongoDB
> 5. None (no database)

Wait for response.

---

#### Question 6 — Type checking (only if applicable)

**If JavaScript / TypeScript was chosen in Q1:**
> **Do you want to use TypeScript or plain JavaScript?**
>
> 1. TypeScript (with strict typing)
> 2. Plain JavaScript

**If Python was chosen in Q1:**
> **Do you want to use type checking with mypy?**
>
> 1. Yes, with mypy
> 2. No type checking

Other languages: skip this question.

---

#### Final confirmation

Show a summary of everything selected and ask for confirmation:

```
Stack summary:
  - Language:      {{LANGUAGE}}
  - Framework:     {{FRAMEWORK}}
  - Packages:      {{PACKAGE_MANAGER}}
  - Testing:       {{TESTING}}
  - Database:      {{DATABASE}}
  - Type check:    {{TYPE_CHECK}}

Continue with this stack? (yes/no)
```

If they answer "no", restart the wizard from Question 1.

If they answer "yes", continue to Step 4.

---

### Step 4 — Generate project scaffold

Run the appropriate commands based on the chosen stack.

#### Initialization commands by stack

| Language | Manager | Base command |
|----------|---------|-------------|
| Python | Poetry | `poetry new --name <name> .` |
| Python | pip | `mkdir -p src tests && echo "" > src/__init__.py && echo "" > tests/__init__.py` |
| Python | uv | `uv init --name <name>` |
| JS/TS | npm | `npm init -y` |
| JS/TS | yarn | `yarn init -y` |
| JS/TS | pnpm | `pnpm init` |
| JS/TS | bun | `bun init -y` |
| Go | go mod | `go mod init <name>` |
| Rust | cargo | `cargo init --name <name>` |
| Ruby | bundler | `bundle init` |

#### Framework installation

| Language | Framework | Manager | Command |
|----------|-----------|---------|---------|
| Python | FastAPI | Poetry | `poetry add fastapi uvicorn` |
| Python | FastAPI | pip | `mkdir -p src && echo "fastapi\nuvicorn" > requirements.txt` |
| Python | FastAPI | uv | `uv add fastapi uvicorn` |
| Python | Django | Poetry | `poetry add django` + `poetry run django-admin startproject core .` |
| Python | Django | pip | `pip install django` + `django-admin startproject core .` |
| Python | Django | uv | `uv add django` + `uv run django-admin startproject core .` |
| Python | Flask | Poetry | `poetry add flask` |
| Python | Flask | pip | `echo "flask" > requirements.txt` |
| Python | Flask | uv | `uv add flask` |
| Python | Litestar | Poetry | `poetry add litestar` |
| Python | Litestar | pip | `echo "litestar" > requirements.txt` |
| Python | Litestar | uv | `uv add litestar` |
| JS/TS | Next.js | npm | `npx create-next-app@latest . --typescript` |
| JS/TS | Next.js | yarn | `yarn create next-app . --typescript` |
| JS/TS | Next.js | pnpm | `pnpm create next-app@latest . --typescript` |
| JS/TS | Express | npm | Install manually: `npm install express` + `npm install -D typescript @types/node @types/express` (if TS) |
| JS/TS | NestJS | npm | `npx @nestjs/cli new .` |
| JS/TS | React | npm | `npm create vite@latest . -- --template react-ts` (or `react` for JS) |
| JS/TS | Vue | npm | `npm create vite@latest . -- --template vue-ts` (or `vue` for JS) |
| Go | Chi | go mod | `go get github.com/go-chi/chi/v5` |
| Go | Gin | go mod | `go get github.com/gin-gonic/gin` |
| Go | Fiber | go mod | `go get github.com/gofiber/fiber/v2` |
| Go | Echo | go mod | `go get github.com/labstack/echo/v4` |
| Rust | Actix | cargo | Add `actix-web` and `actix-rt` to `Cargo.toml` |
| Rust | Axum | cargo | Add `axum` and `tokio` to `Cargo.toml` |
| Rust | Rocket | cargo | Add `rocket` to `Cargo.toml` |
| Ruby | Rails | bundler | `rails new .` |
| Ruby | Sinatra | bundler | Add `gem "sinatra"` to `Gemfile` |

#### Testing installation

| Language | Testing | Manager | Command |
|----------|---------|---------|---------|
| Python | pytest | Poetry | `poetry add --dev pytest` |
| Python | pytest | pip | `echo "pytest" >> requirements-dev.txt` |
| Python | pytest | uv | `uv add --dev pytest` |
| JS/TS | Jest | npm | `npm install -D jest @types/jest ts-jest` (if TS) |
| JS/TS | Vitest | npm | `npm install -D vitest` |
| Go | testify | go mod | `go get github.com/stretchr/testify` |
| Rust | rstest | cargo | Add `rstest` to `dev-dependencies` in `Cargo.toml` |
| Ruby | RSpec | bundler | Add `gem "rspec"` to `Gemfile` + `bundle install` + `rails generate rspec:install` (if Rails) |
| Ruby | Minitest | bundler | Add `gem "minitest"` to `Gemfile` + `bundle install` |

#### Generate `.gitignore`

Create a `.gitignore` at the root adapted to the stack. Use standard content from [gitignore.io](https://www.toptal.com/developers/gitignore) for the chosen language and framework.

It must include entries at least for:
- The specific language (e.g., `__pycache__/`, `node_modules/`, `target/`, `vendor/`)
- The common editor/IDE (`.vscode/`, `.idea/`)
- The operating system (`.DS_Store`, `Thumbs.db`)
- Environment files (`.env`, `.env.local`)
- The `.quinoto-spec/` directory (always)

#### Generate `README.md`

Create a basic `README.md` with:

```markdown
# {{PROJECT_NAME}}

## Stack

- **Language:** {{LANGUAGE}}
- **Framework:** {{FRAMEWORK}}
- **Package manager:** {{PACKAGE_MANAGER}}
- **Testing:** {{TESTING}}
{{IF_DB}}- **Database:** {{DATABASE}}
{{IF_TYPECHECK}}- **Type checking:** {{TYPE_CHECK}}

## Setup

{{INSTALLATION_COMMANDS}}

{{RUN_COMMAND}}

## Testing

{{TEST_COMMAND}}

## Structure

```
{{DIRECTORY_STRUCTURE}}
```
```

The project name is derived from the current directory name (`basename $(pwd)`), or ask the user if the directory has a generic name (e.g., `project`, `new-project`, `my-app`).

---

### Step 5 — Create directory structure

Create the following structure:

```
.quinoto-spec/
├── schema.yaml
├── config.yaml
├── specs/
│   └── README.md
├── discovery/
│   └── README.md
├── proposals/
├── scripts/
├── rfc/
└── changelog/
    └── .gitignore
```

### Schema YAML

Create `.quinoto-spec/schema.yaml` by copying `agent-dist/templates/schema-template.yaml`:

The schema defines the artifact DAG (proposal, delta-specs, design, user-stories, tasks) and their dependencies. The artifact engine (`quinotospec-artifact-engine`) uses this schema to calculate state (done/ready/blocked).

Customization: `@quinotospec.schema-fork` allows adapting the schema to the team's workflow.

### Configuration and dynamic AGENTS

Create `.quinoto-spec/config.yaml` from `agent-dist/templates/config-template.yml`, resolving `PROJECT_NAME`, `STACK`, `LANGUAGE`, and `OUTPUT_LANGUAGE` with the wizard data. Keep `workflows.active`, `workflows.optional`, `rules.strictness`, and `extensions`.

**`OUTPUT_LANGUAGE` resolution:**
1. If the user already selected an output language during this init session (from the wizard or a `--lang` flag), use that value.
2. Otherwise, ask the user: **"What language do you want QuinotoSpec to use for generating documentation (proposals, user stories, tasks, discovery, changelog)?"**
3. Accept free-text or one of: `english`, `spanish`, `portuguese`, `french`, `german`, `italian`.
4. Write the chosen value to the `output_language` field in `config.yaml`.

Then generate the project reference file:

```bash
python3 agent-dist/skills/quinotospec-update-agents/update_agents.py \
  --root . --config .quinoto-spec/config.yaml --write
```

Do not edit `AGENTS.md` manually; change `config.yaml` and regenerate.

### Specs README

The `specs/README.md` must contain:

```markdown
# Specs — Source of Truth

This directory contains the canonical specification of the system, organized by domain/service.

Each subdirectory represents a domain (e.g., `auth/`, `payments/`, `ui/`) and contains a `spec.md` with the current system requirements.

## Format

Specs use the requirements format with GIVEN/WHEN/THEN scenarios (optional):

### Requirement: Name
The system SHALL...

#### Scenario: Name (optional)
- **GIVEN** precondition
- **WHEN** action
- **THEN** expected outcome

## Update

Specs are automatically updated when archiving proposals that contain `delta-specs/`.
See `@quinotospec.archive` for details of the merge engine.

## Initialization

For existing projects without specs/, run `@quinotospec.specs-init` to generate initial specs from discovery or existing proposals.
```

The `discovery/README.md` must contain:

```markdown
# Discovery

Run `@quinotospec.discovery` to generate the 8 project documentation files.
```

---

### Step 6 — Create prefix-registry.md

Create `.quinoto-spec/prefix-registry.md` with the empty table:

```markdown
# Prefix Registry

| Prefix | Proposal | Registration Date |
|--------|----------|-------------------|
```

---

### Step 7 — Create changelog/ and .gitignore (v2)

Create the `.quinoto-spec/changelog/` directory with a `.gitignore` that excludes INDEX.md:

```bash
mkdir -p .quinoto-spec/changelog
```

Create `.quinoto-spec/changelog/.gitignore`:

```gitignore
INDEX.md
```

**Note on format:** QuinotoSpec uses v2 format (append-only) by default. Each entry is a separate file `changelog/YYYY-MM-DD-PREFIX-SLUG.md`. INDEX.md is regenerable and gitignored — never committed.

If backward compatibility with older QuinotoSpec versions (v2.4.0 or earlier) is required, also add `.quinoto-spec/quinoto-spec-changelog.md` (legacy v1 format). The `quinotospec-update-changelog` skill automatically detects the active format.

Create the first entry with v2 autodetection:

Use the `quinotospec-update-changelog` skill to create the first entry in `changelog/`:
- **Title**: QuinotoSpec Initialized
- **Summary**: Created the base structure of `.quinoto-spec/` and the `changelog/` directory (v2 format).

**If scaffold was generated**, add to the summary:
- Project scaffold generated with: {{LANGUAGE}} + {{FRAMEWORK}} ({{PACKAGE_MANAGER}})

**Prefix registration**: Generate a unique prefix with mnemonic `INIT` (e.g., `INIT-a1b2`) and register it in `.quinoto-spec/prefix-registry.md`. Use this prefix as part of the changelog filename: `changelog/YYYY-MM-DD-INIT-xxxx-quinotospec-initialized.md`.

---

### Step 8 — Copy AGENTS.md (optional)

If `--with-agents` is used and `AGENTS.md` does not exist at the project root:
1. Find `AGENTS.md` in the installed QuinotoSpec package.
2. Copy it to the project root.
3. If the source file is not found, warn and continue.

---

### Step 9 — Summary and next steps

Show the user:

**If scaffold was generated:**
```
✓ Scaffold generated with {{LANGUAGE}} + {{FRAMEWORK}} ({{PACKAGE_MANAGER}})
✓ .gitignore and README.md created
✓ QuinotoSpec structure initialized in .quinoto-spec/
✓ specs/ created — awaiting initialization

Next steps:
  1. @quinotospec.specs-init        → Initialize specs from discovery
  2. @quinotospec.discovery         → Document the project
  3. Complete discovery/08-product-and-agreements.md
  4. @quinotospec.create-proposal   → Proposals will generate delta-specs/
```

**If scaffold was NOT generated (existing project):**
```
✓ QuinotoSpec structure initialized in .quinoto-spec/
✓ specs/ created — awaiting initialization

Next steps:
  1. @quinotospec.specs-init        → Initialize specs from discovery
  2. @quinotospec.discovery         → Document the project (if not yet run)
  3. Complete discovery/08-product-and-agreements.md
  4. @quinotospec.create-proposal   → Proposals will generate delta-specs/
```

---

### Step 10 — Verify Changelog

Verify the entry was created correctly:

- If v2: `ls .quinoto-spec/changelog/` should show a file `YYYY-MM-DD-INIT-xxxx-quinotospec-initialized.md` (or similar).
- If v1 was forced: `.quinoto-spec/quinoto-spec-changelog.md` must exist with the corresponding entry.

**Note on prefix:** For system events (init, migrate), use the prefix `INIT-xxxx` where `xxxx` is a unique 4-character alphanumeric suffix. Register the prefix in `.quinoto-spec/prefix-registry.md`.

---

## Modes and Flags

| Flag | Description |
|------|-------------|
| `--force` | Reinitialize even if `.quinoto-spec/` exists (preserves discovery and proposals) |
| `--with-agents` | Copy `AGENTS.md` to the project root |
| `--stack <stack>` | Specify stack directly without interactive wizard. Format: `language:framework:package-manager:testing:database`. Example: `python:fastapi:poetry:pytest:sqlite`. Use `none` for optional fields. Only works on empty projects. |
| `--no-scaffold` | Skip empty project detection and wizard. Only creates `.quinoto-spec/` structure. Classic behavior. |

---

## Examples

```
# Existing project: only creates .quinoto-spec/ structure
@quinotospec.init

# Existing project: structure + AGENTS.md
@quinotospec.init --with-agents

# Force reinitialization
@quinotospec.init --force

# Empty project: interactive stack wizard
@quinotospec.init

# Empty project: skip wizard, only .quinoto-spec/ structure
@quinotospec.init --no-scaffold

# Empty project: direct stack, no questions
@quinotospec.init --stack python:fastapi:poetry:pytest:sqlite

# Empty project: Go without framework or database
@quinotospec.init --stack go:none:go_mod:stdlib:none

# Empty project: Next.js with TypeScript, Vitest, no DB
@quinotospec.init --stack typescript:nextjs:pnpm:vitest:none

# Empty project: scaffold + AGENTS.md
@quinotospec.init --with-agents --stack ruby:rails:bundler:rspec:postgresql
```
