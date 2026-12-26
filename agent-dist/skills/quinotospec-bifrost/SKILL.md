---
name: quinotospec-bifrost
description: The Rainbow Bridge — multi-repo federation with federated schema, git notes sync and bridged context watched by Heimdallr.
---

# Skill: Quinotospec Bifrost — The Rainbow Bridge

> Bifrost connects Asgard and Midgard. This bridge connects your repos without collapsing.

## When to use

- You have 2+ repos with `.quinoto-spec/` and need consolidated `stack-discovery` without copying files
- Current `sync` only copies state, does not validate federated schema or cross-repo contract drift
- As a prerequisite for multi-repo Mimir

## Invocation

```bash
/quinotospec-bifrost --init                    # creates .quinoto-spec/federation.yaml
/quinotospec-bifrost --sync                    # push/pull git notes + validate
/quinotospec-bifrost --status                  # federated table + drift
```

## Behavior

### 1. Federation.yaml

```yaml
# .quinoto-spec/federation.yaml
federation: quinoto-phalanx
version: 1
repos:
  - path: ../quinotospec-auth
    role: auth
    schema: .quinoto-spec/schema.yaml
  - path: ../quinotospec-pay
    role: payments
    schema: .quinoto-spec/schema.yaml
bridge:
  discovery: stack-discovery  # consolidates 01-stack-profile.md from each repo
  specs: federated            # specs/<domain>/spec.md per repo, federated index
  changelog: aggregated       # changelog-view --federated
```

Bifrost does not copy `specs/` — it generates `federation/index.md` with links and validates there are no cross-repo duplicate `REQUIREMENT`s (via Valkyrie scoring if conflict).

### 2. Sync

- Uses `git notes --ref=refs/notes/quinotospec-events` (already used by claim-task) + `git push origin refs/notes/quinotospec-events`
- `quinotospec-sync` delegated for state, Bifrost adds validation:
  - `jormungandr --federated` detects cross-repo cycle `auth requires payments requires auth`
  - `huginn-muninn --federated` reports S_final per repo + aggregated

### 3. Federated status

```
Repo      | S_final | Proposals  | Drift | Bridge
auth      | 0.42    | 2 active   | OK    | synced 2m ago
payments  | 0.67    | 1 blocked  | WARN contract drift v2/auth | sync needed
```

## Rules

- Never breaks Asgard (central repo) — if a repo doesn't have `.quinoto-spec/`, Bifrost initializes it via `specs-init` in federated mode, no overwrite
- Requires versioned `federation.yaml`; changes require `valkyrie` rank if there is a domain conflict
