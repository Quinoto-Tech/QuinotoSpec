---
name: quinotospec-search
description: Filtered search over Mimir's BM25 index with file:line citations, filters by type, prefix, date, and status.
---

# Skill: quinotospec-search

Smart and filtered search within `.quinoto-spec/` and the project's changelog. **Single backend: the BM25 index from `quinotospec-mimir`** — this skill doesn't maintain a parallel engine, it only adds filters the index doesn't apply on its own.

> Scoring source of truth: `agent-dist/skills/quinotospec-mimir/search.py` (BM25, `k1=1.5`, `b=0.75`, stdlib only). This skill builds/uses `.quinoto-spec/mimir/index.json` and filters `chunk` by metadata.

## When to use

- Search for a term in discovery, specs, proposals, and changelog with `file:line` citation
- Locate tasks or stories by prefix before opening a proposal
- Find previous decisions (avoids duplicating with `mimir --trace`)

## Invocation

```bash
python3 -B agent-dist/skills/quinotospec-search/search.py --root . --query "authentication"
python3 -B agent-dist/skills/quinotospec-search/search.py --root . --query "login" --type task
python3 -B agent-dist/skills/quinotospec-search/search.py --root . --query "endpoint" --prefix AUTH --since 2026-01-01
python3 -B agent-dist/skills/quinotospec-search/search.py --root . --query "security" --json --limit 5
python3 -B agent-dist/skills/quinotospec-search/search.py --root . --query "criteria" --cite
```

## Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--query TEXT` | Text to search (also accepts query as positional) | required |
| `--type` | `all`, `proposal`, `task`, `story`, `discovery`, `spec` | `all` |
| `--prefix` | Proposal prefix (e.g., `AUTH`, `PAY`) | — |
| `--since` | Minimum date `YYYY-MM-DD` (uses `fecha` metadata or name prefix) | — |
| `--status` | Declared status (`In Progress`, `Completed`, `Archived`) | — |
| `--limit N` | Maximum results | `10` |
| `--cite` | Includes up to 6 lines of context per result | off |
| `--json` | JSON output with stable structure | off |

## Behavior

1. **Index**: if `.quinoto-spec/mimir/index.json` doesn't exist, run `quinotospec-mimir/index.py` once to build it. If you suspect staleness, run `index.py --full`.
2. **Scoring**: delegates to `quinotospec-mimir/search.py` (`bm25_search`), doesn't re-tokenize the corpus on its own.
3. **Filters**: applied on `chunk` metadata (file, prefix, date) and, for `--status`, on the `**Status:**`/`**Estado:**` of the file. Statuses match across languages (`completed` also finds `Completada`).
4. **Output**: `file:line_start-line_end`, score, and metadata in text; JSON array with `schema_version: 1` in `--json` mode.

## Notes

- Search is case-insensitive; terms follow Mimir's BM25 tokenization (no external stopwords).
- If `.quinoto-spec/` doesn't exist, the index is empty: run `@quinotospec.discovery` first.
- For prefix lineage (proposal → stories → tasks → changelog) use `/quinotospec-mimir --trace PREFIX`.
- `INDEX.md` and `.quinoto-spec/mimir/` are regenerable artifacts, not source of truth.
