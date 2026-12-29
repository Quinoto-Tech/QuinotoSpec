---
date: 2026-12-29
prefix: ZZZZ
slug: release-3-5-1-windows-single-parser
format: v2
type: change
---

## [2026-12-29] - Release 3.5.1: Windows support, safer statuses, and a single parser

### Summary
- Bumped version from `3.5.0` to `3.5.1` (patch: fixes and improvements only).
- Windows: UTF-8 output in every script and hook, POSIX paths in indexes and JSON, `.gitattributes` with LF, and `windows-latest` in CI.
- `normalize_status`: negated or partial statuses are never read as completed; `Unblocked` is no longer `blocked`.
- Tasks can reference several stories or `all`; `story_ids` added to the contract JSON.
- `agent-dist/ui/readers.py` delegates to `contract.py` instead of keeping its own parser.
- Added `tests/test-parser-robustness.py`.

**Time Saved**: ~7h (AI: 1h vs Human: 8h)
