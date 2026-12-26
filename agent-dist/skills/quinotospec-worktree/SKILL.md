---
name: quinotospec-worktree
description: Isolate implementation in a secure Git worktree, reusing existing isolation and verifying a clean baseline.
---

# Skill: QuinotoSpec Worktree

Use this skill when `quinotospec.apply` requests `USE_WORKTREE=true` or when the user asks to isolate an implementation in a Git worktree. The skill is prompt-only: it validates and guides operations, but must not invent a native API or hide project errors.

## Index

- [Input Contract](#input-contract)
- [Decision Flow](#decision-flow)
- [Project Setup](#project-setup)
- [Clean Baseline](#clean-baseline)
- [Sandbox Fallback](#sandbox-fallback)
- [Security and Limits](#security-and-limits)
- [Integration with Apply](#integration-with-apply)

## Input Contract

- `TASK_ID`: canonical task already resolved by Apply.
- `BRANCH_NAME`: branch name already resolved by Apply.
- `BASE_REF`: explicit base reference; do not guess it if the repository does not define it.
- `USE_WORKTREE`: boolean; defaults to `false`.
- `WORKTREE_PATH`: optional path; if missing, selects the first safe location according to the priority in this document.

Validate values against the repository before using them. Reject paths with `..`, unexpected separators, line breaks, NUL, and branch names that do not follow the project convention. Do not use `eval`.

## Decision Flow

### Step 0: Detect Existing Isolation

From the repository root, run:

```bash
repo_root=$(git rev-parse --show-toplevel)
git_dir=$(git rev-parse --git-dir)
git_common=$(git rev-parse --git-common-dir)
```

Normalize all three paths to absolute paths before comparing. If `GIT_DIR != GIT_COMMON`, the checkout is already a linked worktree: do not create another, reuse the existing context, and record the current path and branch.

If the directory is not a Git repository, stop the flow and report the blocker.

### Step 1: Prefer Native Tools

1. Detect if the IDE or agent exposes a native worktree tool.
2. Pass it the root, `TASK_ID`, `BRANCH_NAME`, `BASE_REF`, and the requested path.
3. Verify the result with `git rev-parse --show-toplevel`, `git status --short`, `git branch --show-current`, and the `GIT_DIR`/`GIT_COMMON` comparison.
4. Only continue if the tool returns an isolated and verifiable checkout.

If the native tool does not exist, do not simulate it: proceed to the Git fallback.

### Step 2: Use `git worktree` as Fallback

Before creating anything:

1. Check `git rev-parse --show-toplevel` and `git status --short`.
2. If there are uncommitted changes, do not `stash`, copy, or auto-clean. Ask the user and document the blocker.
3. Verify the branch is not already checked out in another worktree.
4. Select the first safe directory from this priority:
   - `.worktrees/`
   - `worktrees/`
   - `~/.config/quinotospec/worktrees/`
5. For each candidate inside the repository, run before creating:
   ```bash
   git check-ignore -q -- "$WORKTREE_PATH"
   ```
   If not ignored, stop the flow and request a decision; do not silently edit `.gitignore`.
6. Verify the destination is not an unexpected symlink, that its permissions are private, and that it does not contain secrets or data from another project.
7. Create the worktree with the resolved branch, without `--force`:
   ```bash
   git worktree add -b "$BRANCH_NAME" "$WORKTREE_PATH" "$BASE_REF"
   ```
   If the branch already exists and is free, attach it without creating another branch. Never duplicate branch creation with `git checkout -b`.
8. Explicitly switch the operational context to the created worktree and repeat the Step 0 verifications.

## Project Setup

After isolating the workspace:

1. Read `.quinoto-spec/discovery/01-stack-profile.md`.
2. If missing or stale, run `quinotospec-stack-detect` and do not invent commands.
3. Request confirmation before downloading dependencies or running installation scripts for the target project.
4. After confirmation, run the installation command defined by the stack and its lockfile (`npm ci`, `pnpm install --frozen-lockfile`, `poetry install`, `bundle install`, `go mod download`, or `cargo fetch`); do not invent flags.
5. Do not confuse project dependency installation with `install.sh`, which installs QuinotoSpec in the IDE.

## Clean Baseline

Before TDD, run the test command from `01-stack-profile.md` in the worktree:

- `npm test` for the detected stack;
- `pytest`;
- `bundle exec rspec`;
- `go test ./...`;
- `cargo test`;
- or the specific command declared by the project.

The baseline must pass before writing the RED test. If it fails due to environment, installation, or existing regression, stop Apply and use `quinotospec-debug`; a failing baseline is not a TDD RED.

Report to the user the path, branch, base, detected stack, and baseline result.

## Sandbox Fallback

If a permissions error occurs when using a local candidate or the global location:

1. Do not use `chmod 777`, privilege escalation, or a shared path.
2. Create a private sandbox with `mktemp -d` under `${TMPDIR:-/tmp}` with `700` permissions.
3. Verify it does not contain secrets, IDE data, or files from another project.
4. Retry only the worktree creation in that sandbox; do not automatically copy uncommitted changes.
5. If the sandbox also fails, stop the flow and report the exact error.

## Security and Limits

- Do not run `git push`, `git merge`, `git worktree remove`, `git worktree prune`, `git branch -D`, `rm -rf`, or auto-cleanup.
- Do not use `--force`, silent `--detach`, automatic `stash`, or `chmod 777`.
- Do not delete or modify `.gitignore` without authorization.
- Do not copy `.env`, credentials, tokens, or ignored configuration from the original checkout.
- Always verify the actual repository root before each sensitive action.
- Post-cleanup requires explicit confirmation and review of uncommitted changes.

## Integration with Apply

If `USE_WORKTREE=false`, Apply continues in the current checkout. If `USE_WORKTREE=true`, the mandatory order is:

1. canonical contract and context;
2. constitutional gate;
3. worktree and clean baseline;
4. `quinotospec-receive-review` if the change comes from feedback;
5. `quinotospec-tdd`, implementation, debug, and verification in that same path;
6. changelog and `quinotospec-mark-done` in that same context.

Do not implement in the original checkout after creating a worktree. If you cannot switch context, stop work.
