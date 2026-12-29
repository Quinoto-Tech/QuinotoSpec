# Fix: bilingual metadata parsers

- **Date**: 2026-12-29 01:03
- **Description**: The shipped templates were translated to English, but the parsers still looked for Spanish field names.
- **Expected behavior**: Artifacts filled from `agent-dist/templates` pass `contract.py validate --strict`, and every reader accepts English and Spanish labels.
- **Current behavior (before the fix)**: A proposal filled from the template failed with `proposal.date.missing` and `proposal.status.invalid`; affected services, related story and files were silently empty; an active English constitution was reported as `unknown`.
- **Detected stack**: Markdown + Bash + Python (stdlib); runner `tests/run-all-tests.sh`.

## Root cause

Each reader hard-coded its own Spanish labels, and the only contract fixtures were Spanish, so no test exercised the real templates.

## Changes

- `agent-dist/lib/quinotospec_common.py`: new `bold_field` helper (case and accent insensitive, colon inside or outside the bold).
- `contract.py`: English aliases for proposal, story and task fields, `Proposed`/`Proposal` statuses, `Executive Summary`, and `[Date: ...]` changelog headings.
- `constitution_validate.py`, `ui/readers.py`, Mimir `index.py`/`search.py`, `search.py`, Blood-Bond `predictor.py`: both languages.
- Mimir: explicit UTF-8 file IO, and `meta_version` so older indexes refresh their metadata.
- Skills and `schema-template.yaml`: removed leftover Spanish-only instructions.
- `docs/ARTIFACT-CONTRACT.md`: English examples plus a label alias table.
- `tests/test-templates-contract.py` (new, run by `tests/test-contract.sh`).

## Evidence

- RED: 21 failures across 14 tests before the fix.
- GREEN: 14 tests pass, with and without `PYTHONUTF8=1` on Windows.
- Pre-existing on Windows, unrelated to this fix: `test-backup`, `test-bootstrap`, `test-install-e2e`, `test-installed-paths`, `test-nordic-skills`, `test-review-playwright`.

## Follow-up (release 3.5.1)

The Windows failures listed above were fixed next, together with the status, multi-story, and single-parser issues found during this fix. See `CHANGELOG.md` 3.5.1 and `tests/test-parser-robustness.py`.
