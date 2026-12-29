## [2026-12-28] - Brainstorm Feature Added

### Summary
- Added new skill `quinotospec-brainstorm` (`agent-dist/skills/quinotospec-brainstorm/SKILL.md`) for pre-proposal ideation.
- Brainstorm mixes PRD and RFC lenses, always runs Party Mode (mandatory), and uses discovery (`.quinoto-spec/discovery/`) plus changelog (`contract.py changelog --json`) as its knowledge base.
- Added command stub `agent-dist/workflows/quinotospec.brainstorm.md` (delegates to the skill; verified with `generate-command-stubs.py --check`).
- Updated `AGENTS.md` and `README.md` to include brainstorm in the main cycle/complementary workflows.

**Time Saved**: ~2h (AI: 8m vs Human: 2h)
