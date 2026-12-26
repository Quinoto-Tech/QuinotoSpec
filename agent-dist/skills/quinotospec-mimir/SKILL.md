---
name: quinotospec-mimir
description: The Wise Head — exact-cite BM25 index over discovery/specs/proposals. Answers why with file:line, no external LLM.
---

# Skill: Quinotospec Mimir — The Wise Head (BM25)

> Mimir's head under Yggdrasil: living memory without hallucination. stdlib only, offline.

## When to use

- `Why was X decided?` — before `create-proposal` to avoid duplicating
- `mimir --trace PREFIX` — full lineage of a prefix
- As a gate for `create-proposal`: if a similar decision exists in `_archived/` → suggest reusing

## Invocation

```bash
/quinotospec-mimir "why TOTP for 2FA?" --cite
/quinotospec-mimir --trace AUTH-a1b2
/quinotospec-mimir --reindex
/quinotospec-mimir --check   # validates stale index?
```

## Behavior

### 1. Index (pure BM25, no external deps)

Source: `.quinoto-spec/discovery/*.md + specs/**/*.md + proposals/**/proposal.md + proposals/**/_archived/** + docs/ARCHITECTURE.md + CHANGELOG.md + schema.yaml`

Chunking: by `### Requirement:` / `## ADDED|MODIFIED` / `##` heading — each chunk stores `file:line_start-line_end` + `prefix/slug/date` (frontmatter).

Index: `mimir-index.json` in `.quinoto-spec/mimir/` (gitignored, regenerable) + `mimir-sources.json` (SHA1 hashes per file for incremental invalidation).

BM25 formula: `k1=1.5, b=0.75`, tokenizes `re.split(r"\W+", lower)`, no external stopwords (short inline ES/EN list).

Implementation: `agent-dist/skills/quinotospec-mimir/index.py` (stdlib only) and `search.py`.

No embeddings, no network, no API.

### 2. Search --cite

```
query: "TOTP 2FA"
1. [score 4.21] proposals/2026-06-11-auth-jwt/delta-specs/auth/spec.md:12-18 (AUTH-a1b2, 2026-06-11)
   > ### Requirement: Two-Factor Authentication
   > The system SHALL support TOTP...

2. [score 2.03] discovery/07-findings-and-recommendations.md:42 (2026-08-28)
   > Recommendation: Add TOTP...
```

Always cites verbatim + `file:line`, never paraphrases without source.

### 3. Trace

`--trace AUTH-a1b2` lists chronologically: `proposal.md -> delta-specs -> user-stories -> changelog entry -> archive merge -> specs/`

### 4. Gate create-proposal

If top1 score > threshold 2.5 and it is a decision with contradictory `Reason:`, Mimir warns:

```
⚠️  Similar decision found: AUTH-a1b2 TOTP (2026-06-11) with Reason: compliance
   Do you want MODIFIED instead of ADDED? (Was: ...)
```

## Rules

- Offline, stdlib only, `mimir-index.json` gitignored (like `changelog/INDEX.md`)
- Never invents — if no hit >1.0, responds "Not found in index (reindex?)"
- Incremental reindex: only files with changed hash (uses `mimir-sources.json`)

## Structure

```
agent-dist/skills/quinotospec-mimir/
├── SKILL.md
├── index.py   # generates .quinoto-spec/mimir/index.json
└── search.py  # BM25 query + --cite / --trace
```
