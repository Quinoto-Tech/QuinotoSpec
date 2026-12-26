## [Date: 2026-12-26] - Add output language configuration system

### Summary
- Added `output_language` field to `config-template.yml` so each project can configure its documentation language
- Updated `agent-defaults.toml` to use English as default language (was `espanol`)
- Added **Language check (MANDATORY)** section to `quinotospec-bootstrap.md` — prompts user if no language is configured
- Added `output_language` instruction to 13 skills that generate documentation:
  - `quinotospec-create-proposal`
  - `quinotospec-create-user-stories`
  - `quinotospec-create-tasks`
  - `quinotospec-create-prd`
  - `quinotospec-create-rfc`
  - `quinotospec-discovery`
  - `quinotospec-init`
  - `quinotospec-onboard`
  - `quinotospec-retrospective`
  - `quinotospec-review`
  - `quinotospec-review-handoff`
  - `quinotospec-tiwaz-rune`
  - `quinotospec-update-changelog`

### Behavior
- If `output_language` is configured in `.quinoto-spec/config.yaml`, all generated artifacts use that language
- If not configured, the bootstrap asks the user and saves the choice
- Falls back to English if no configuration exists

### Impact
- Framework remains in English (internal instructions, skill prompts)
- Generated documentation (proposals, user stories, tasks, discovery, changelog) respects user's language preference
- Enables non-English speakers to use QuinotoSpec effectively
