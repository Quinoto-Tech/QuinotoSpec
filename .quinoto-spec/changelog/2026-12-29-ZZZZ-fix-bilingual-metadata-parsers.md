---
date: 2026-12-29
prefix: ZZZZ
slug: fix-bilingual-metadata-parsers
format: v2
type: change
---

## [2026-12-29] - Fix: parsers accept English and Spanish metadata

### Summary
- Root cause: templates were translated to English while the parsers kept Spanish-only field names, and no test used the real templates.
- `agent-dist/lib/quinotospec_common.py` — [modified] — shared `bold_field` metadata helper.
- `quinotospec-contract/contract.py`, `quinotospec-rules-enforce/constitution_validate.py`, `ui/readers.py`, `quinotospec-mimir/{index,search}.py`, `quinotospec-search/search.py`, `quinotospec-blood-bond-predictor/predictor.py` — [modified] — accept both languages.
- `create-proposal`, `discovery`, `mark-done`, `health`, `search`, `specs-init` skills and `schema-template.yaml` — [modified] — removed Spanish-only instructions.
- `docs/ARTIFACT-CONTRACT.md` — [modified] — English examples and label alias table.
- `tests/test-templates-contract.py` — [added] — fills the real templates and validates them with `contract.py --strict`.

**Time Saved**: ~3h (AI: 30m vs Human: 3h 30m)
