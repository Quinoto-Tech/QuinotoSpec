---
name: User Stories - VS Code Extension Phase 0 MVP
proposal_id: PROP-VSCE-sxyw-001
prefix: VSCE-sxyw
status: draft
---

# User Stories (VS Code Extension Phase 0 MVP)

**Proposal ID:** PROP-VSCE-sxyw-001
**Prefix:** VSCE-sxyw
**Status:** draft

| ID | User Story | Acceptance Criteria | Priority | Estimate | Service |
|---|---|---|---|---|---|
| US-VSCE-sxyw-001 | As a **developer**, I want **to see my proposals in the VS Code sidebar**, so that **I can navigate between them without using the terminal**. | - [ ] Tree View shows all proposals from `.quinoto-spec/proposals/`<br>- [ ] Each proposal shows: name, status (proposed/in_progress/completed), date<br>- [ ] Click on proposal opens `proposal.md` in editor<br>- [ ] List auto-updates when proposals change<br>- [ ] Grouped by status (active first, archived after)<br>- [ ] Icons per status (⚪ proposed, 🔵 in_progress, ✅ completed) | P1 | L | vscode-extension |
| US-VSCE-sxyw-002 | As a **developer**, I want **to see the adoption level and output language in the Status Bar**, so that **I know my configuration status at a glance**. | - [ ] Status Bar shows QuinotoSpec icon + level (e.g. "QS: L2")<br>- [ ] Shows output language (e.g. "EN" or "ES")<br>- [ ] Click opens `config.yaml` in editor<br>- [ ] Auto-updates when level or language changes<br>- [ ] Tooltip shows details (level name, files created)<br>- [ ] Color changes by level (gray=L1, blue=L2, green=L3, purple=L4) | P2 | S | vscode-extension |
| US-VSCE-sxyw-003 | As a **developer**, I want **to execute QuinotoSpec commands from the Command Palette**, so that **I don't depend on the terminal**. | - [ ] 10 basic commands registered in Command Palette:<br>  • `QuinotoSpec: Initialize`<br>  • `QuinotoSpec: Help`<br>  • `QuinotoSpec: Create Proposal`<br>  • `QuinotoSpec: Create User Stories`<br>  • `QuinotoSpec: Create Tasks`<br>  • `QuinotoSpec: Apply Task`<br>  • `QuinotoSpec: Mark Done`<br>  • `QuinotoSpec: Review`<br>  • `QuinotoSpec: Validate`<br>  • `QuinotoSpec: Update Changelog`<br>- [ ] Each command executes the corresponding workflow<br>- [ ] Visual feedback (notifications) during execution<br>- [ ] Graceful error handling (clear message if fails)<br>- [ ] Commands grouped under "QuinotoSpec:" prefix | P1 | L | vscode-extension |
| US-VSCE-sxyw-004 | As a **developer**, I want **the extension to auto-detect QuinotoSpec projects**, so that **I don't have to activate it manually**. | - [ ] Extension auto-activates if `.quinoto-spec/` exists in workspace<br>- [ ] Does NOT activate in non-QuinotoSpec projects (no resource consumption)<br>- [ ] Detects changes to `.quinoto-spec/` in real-time (< 1s)<br>- [ ] If `.quinoto-spec/` created after opening VS Code, extension activates<br>- [ ] Shows activation notification ("QuinotoSpec detected in this project") | P1 | S | vscode-extension |
| US-VSCE-sxyw-005 | As a **developer**, I want **to install QuinotoSpec from the VS Code Marketplace**, so that **I have a standard installation experience**. | - [ ] Extension published in VS Code Marketplace under name "QuinotoSpec"<br>- [ ] Complete README.md with: description, installation, usage, screenshots<br>- [ ] Official QuinotoSpec icon (tiwaz rune) visible in Marketplace<br>- [ ] Correct categories: "Other", "AI"<br>- [ ] Relevant tags: "quinotospec", "ai", "agent", "methodology"<br>- [ ] Changelog.md with version history<br>- [ ] License: MIT<br>- [ ] Repository link to GitHub<br>- [ ] Installation works with `code --install-extension quinotospec-vscode` | P1 | S | vscode-extension |
| US-VSCE-sxyw-006 | As a **developer**, I want **the extension to work on Windows, Mac and Linux**, so that **I can use it on any operating system**. | - [ ] Tested and functional on Windows 10/11<br>- [ ] Tested and functional on macOS (Intel and Apple Silicon)<br>- [ ] Tested and functional on Linux (Ubuntu, Fedora)<br>- [ ] File paths normalized (using `path.join` instead of hardcoded)<br>- [ ] Terminal commands compatible with PowerShell, Bash, Zsh<br>- [ ] UTF-8 encoding in all files<br>- [ ] Consistent line endings (LF in all files) | P2 | L | vscode-extension |
| US-VSCE-sxyw-007 | As a **developer**, I want **the extension to be fast and stable**, so that **it doesn't affect my productivity**. | - [ ] Activation time < 2 seconds<br>- [ ] Package size < 5MB<br>- [ ] Memory usage < 50MB at rest<br>- [ ] 0 crashes reported in first 1,000 installations<br>- [ ] Does not block VS Code main thread (async operations)<br>- [ ] File watcher uses efficient polling (no CPU spike)<br>- [ ] Lazy loading of non-critical features | P1 | L | vscode-extension |
| US-VSCE-sxyw-008 | As a **new user**, I want **clear extension documentation**, so that **I can start using it quickly**. | - [ ] README.md with: what it is, installation, basic usage, screenshots<br>- [ ] "Getting Started" section with step-by-step example<br>- [ ] "Features" section with functionality list<br>- [ ] "Requirements" section (VS Code 1.95+, QuinotoSpec CLI)<br>- [ ] "Troubleshooting" section with common problems<br>- [ ] Screenshots of: sidebar, status bar, command palette<br>- [ ] Animated GIF showing usage flow<br>- [ ] Link to complete documentation (docs.quinotospec.dev)<br>- [ ] Link to GitHub issues for bug reports | P2 | S | vscode-extension |
| US-VSCE-sxyw-009 | As a **user**, I want **the extension to be well-tested**, so that **I can trust its stability**. | - [ ] Unit tests for all main functions (80%+ coverage)<br>- [ ] Integration tests for: activation, sidebar, commands, status bar<br>- [ ] End-to-end tests on Windows, Mac, Linux<br>- [ ] Performance tests (activation < 2s, memory < 50MB)<br>- [ ] Accessibility tests (screen readers, keyboard navigation)<br>- [ ] CI/CD pipeline that runs tests on each PR<br>- [ ] Manual testing checklist completed by QA<br>- [ ] Beta testing with 10+ users before public release | P1 | L | vscode-extension |
| US-VSCE-sxyw-010 | As a **user**, I want **to receive clear notifications from the extension**, so that **I know what's happening**. | - [ ] Notification when `.quinoto-spec/` detected ("QuinotoSpec detected")<br>- [ ] Notification when new proposal created ("New proposal created: {name}")<br>- [ ] Notification when proposal status changes ("Proposal {name} completed")<br>- [ ] Clear, actionable error notification ("Cannot create proposal: {reason}")<br>- [ ] Non-intrusive notifications (don't block workflow)<br>- [ ] "Don't show again" option for repetitive notifications<br>- [ ] Notification log in VS Code Output channel<br>- [ ] Click on notification opens relevant file | P2 | M | vscode-extension |

**Total story points:** 47

---

## Priority Legend
- **P1:** Must have (MVP blockers)
- **P2:** Should have (important but not blocking)
- **P3:** Nice to have (can defer)

## Estimate Legend
- **XS:** < 2 hours
- **S:** 2-4 hours
- **M:** 4-8 hours
- **L:** 8-16 hours
- **XL:** 16+ hours
