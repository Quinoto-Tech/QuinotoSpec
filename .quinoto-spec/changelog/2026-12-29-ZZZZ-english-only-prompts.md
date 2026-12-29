---
date: 2026-12-29
prefix: ZZZZ
slug: english-only-prompts
format: v2
type: change
---

## [2026-12-29] - English-only prompts and contract docs

### Summary
- Project decision: everything agents read is written in English to reduce token usage.
- Removed Spanish field names from 8 skills and from the examples in `docs/ARTIFACT-CONTRACT.md`; dropped repeated output-language instructions.
- Parsers keep reading Spanish fields for backward compatibility: this repo's own active proposals use them, and an English-only parser reports 18 contract errors.

**Time Saved**: ~50m (AI: 10m vs Human: 1h)
