---
name: quinotospec-quick-dev
description: Fast track for Simple changes — lightweight tech-spec, TDD RED-GREEN-REFACTOR, and verification before done, without user stories.
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.quick-dev` command delegates here by file.

# Skill: Quick Dev

[MASTER INSTRUCTION]
You must implement a **Simple** complexity change without going through the full proposal, user stories, and tasks cycle. The goal is speed with traceability: a short tech-spec, tests first, and evidence before declaring done.

**When to use this workflow:**

- The `quinotospec-complexity-router` classified the change as `simple`
- 2-3 file change in a single service, no DB, auth, or public API
- No active proposal covers the change and creating one isn't justified

**When NOT to use this workflow:**

- The router returns `complex` or `enterprise` -> use `/quinotospec.create-proposal`
- Data schema changes, authentication, public API, or compliance -> minimum `complex`

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| Change description | Yes | What to do and why |
| `--files` `N` | No | Estimated files (to re-run the router) |
| `--services` `N` | No | Affected services |
| `--override simple` | No | Forces the track when the user decides |
| `--party` | No | Multi-agent round table on the approach (optional) |
| `--goldfish` | No | Review with isolated subagents of the change (optional) |

**Invocation:**

```bash
@quinotospec.quick-dev "Add email validation to the contact form"
@quinotospec.quick-dev --files 2 --services 1 "Cache the /health response"
@quinotospec.quick-dev --party "Choose caching strategy for /health"
@quinotospec.quick-dev --goldfish --files 3 "Minor parser refactor"
@quinotospec.quick-dev --party --goldfish "Internal utilities contract change"
```

---

## Step 0 — Routing and context

1. Run the router:

   ```bash
   python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files {N} --services {N} --json
   ```

2. If the resulting track is `complex` or `enterprise`, stop and propose `/quinotospec.create-proposal`.
3. Read `.quinoto-spec/discovery/01-stack-profile.md` to get the stack, test commands, and conventions.
4. Read `.quinoto-spec/constitution.md` if it exists: its principles apply even without a proposal.
5. **Party Mode (optional, only if `--party`)**: if there are approach doubts or trade-offs, open `@quinotospec.party-mode` on the change and save the transcript at `.quinoto-spec/quick-dev/YYYYMMDD-hhmm-{slug}-party.md`; incorporate the consensus into the tech-spec. Without the flag, skip.

## Step 1 — Lightweight tech-spec

Create `.quinoto-spec/quick-dev/YYYYMMDD-hhmm-{slug}.md`:

```markdown
# Quick Dev: {slug}
- **Date**: YYYY-MM-DD HH:MM
- **Track**: simple (router: {rationale})
- **Objective**: {what changes and why}
- **Planned files**: {list}
- **Contract**: {inputs/outputs or expected behavior}
- **Risks**: {what could break}
- **Test plan**: {tests to write}
- **Expected evidence**: `.quinoto-spec/evidence/{ID}/`
```

The tech-spec doesn't replace a proposal: it's a minimal, disposable contract for the change.

## Step 2 — TDD

1. Apply `quinotospec-tdd`: RED -> GREEN -> REFACTOR.
2. Write the failing test first and record the output.
3. Implement the minimal change that makes it pass.
4. Refactor with the test safety net.

## Step 3 — Verification

0. **Goldfish review (optional, only if `--goldfish`)**: reviewers with clean context (isolated subagents) on the diff + tests of the change: does it meet the tech-spec contract? Does it introduce regressions or edge cases? Writes `.quinoto-spec/reviews/{{SLUG}}-goldfish.md` with severity (BLOCKING / WARN / INFO). If no fresh subagents are available, skip only this layer. Without the flag, skip the step.
1. Run the relevant stack suite (`npm test`, `pytest`, `go test ./...`, etc.).
2. Run `bash scripts/validate-all.sh --strict` if the repository uses QuinotoSpec as a package.
3. Register evidence in `.quinoto-spec/evidence/{ID}/` when a task or fix ID exists.
4. Apply `quinotospec-verify-before-done` before declaring the change finished.

## Step 4 — Closure

1. Update the changelog with `/quinotospec.update-changelog`.
2. If the change grew beyond 3 files or touched DB/auth/API, stop and escalate to a formal proposal.
3. Report: files touched, tests run, evidence, and residual risks.

## Rules

- Don't create user stories or `*_tasks.md` files for a `simple` track.
- Don't skip tests or `verify-before-done`, even if the change is small.
- If a new external dependency or public contract change appears, escalate to `complex`.
- The tech-spec must live in `.quinoto-spec/quick-dev/` and not be mixed with `proposals/`.


## When to use

- The `quinotospec-complexity-router` classified the change as `simple`
- 2-3 file change in a single service, no DB, auth, or public API
- No active proposal covers the change and creating one isn't justified

## When NOT to use

- The router returns `complex` or `enterprise` -> use `/quinotospec.create-proposal` (or `/quinotospec.flow`)
- Data schema changes, authentication, public API, or compliance -> minimum `complex`

## Optional flags

- `--party`: multi-agent round table on the approach (disabled by default).
- `--goldfish`: review with isolated subagents of the change (disabled by default).

## Invocation

```bash
@quinotospec.quick-dev "Add email validation to the contact form"
@quinotospec.quick-dev --files 2 --services 1 "Cache the /health response"
@quinotospec.quick-dev --party "Choose caching strategy for /health"
@quinotospec.quick-dev --goldfish --files 3 "Minor parser refactor"
@quinotospec.quick-dev --party --goldfish "Internal utilities contract change"
```

## Execution Steps

### 1. Routing and context
- Run `python3 -B agent-dist/skills/quinotospec-complexity-router/router.py --files {N} --services {N} --json`.
- If the track is `complex` or `enterprise`, stop and propose `/quinotospec.create-proposal`.
- Read `.quinoto-spec/discovery/01-stack-profile.md` (stack, test commands, conventions) and `.quinoto-spec/constitution.md` if it exists.
- **Party Mode (optional, only if `--party`)**: round table on the approach; saves `.quinoto-spec/quick-dev/...-party.md` and incorporates consensus. Without the flag, skip.

### 2. Lightweight tech-spec
Create `.quinoto-spec/quick-dev/YYYYMMDD-hhmm-{slug}.md` with: objective, planned files, contract (inputs/outputs), risks, test plan, and expected evidence. It doesn't replace a proposal: it's a minimal, disposable contract.

### 3. TDD
Apply `quinotospec-tdd`: RED -> GREEN -> REFACTOR, recording command and output for each phase.

### 4. Verification
- **Goldfish review (optional, only if `--goldfish`)**: reviewers with clean context on the diff + tests; writes `.quinoto-spec/reviews/{slug}-goldfish.md` with severity. Without the flag, skip.
- Relevant stack suite + `bash scripts/validate-all.sh --strict` if the repo uses QuinotoSpec as a package.
- Register evidence in `.quinoto-spec/evidence/{ID}/` when a task or fix ID exists.
- Apply `quinotospec-verify-before-done` before declaring finished.

### 5. Closure
- Update changelog with `/quinotospec.update-changelog`.
- If the change grew beyond 3 files or touched DB/auth/API, escalate to a formal proposal.
- Report files touched, tests run, evidence, and residual risks.
