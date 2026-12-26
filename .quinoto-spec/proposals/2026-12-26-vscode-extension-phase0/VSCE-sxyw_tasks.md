---
name: Tasks - VS Code Extension Phase 0 MVP
proposal_id: PROP-VSCE-sxyw-001
prefix: VSCE-sxyw
status: draft
---

# Task Plan (VS Code Extension Phase 0 MVP)

**Proposal ID:** PROP-VSCE-sxyw-001
**Prefix:** VSCE-sxyw
**Status:** draft

| ID | Type | Title | Description | Related Story | Service | Files to Modify | Estimate | Priority | Dependencies | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| TSK-VSCE-sxyw-001 | implementation | Project setup | Create initial project structure with package.json, tsconfig.json, dependencies, and build scripts. Install core deps: chokidar, yaml, @vscode/codicons. DevDeps: typescript, esbuild, vitest, @types/vscode | US-VSCE-sxyw-005 | vscode-extension | quinotospec-vscode/package.json, quinotospec-vscode/tsconfig.json, quinotospec-vscode/.gitignore, quinotospec-vscode/.vscodeignore | L | P1 | — | [ ] |
| TSK-VSCE-sxyw-002 | implementation | Extension entry point | Implement src/extension.ts with activate() and deactivate() functions. Register activation notification. Configure build to generate dist/extension.js | US-VSCE-sxyw-004 | vscode-extension | quinotospec-vscode/src/extension.ts | M | P1 | TSK-VSCE-sxyw-001 | [ ] |
| TSK-VSCE-sxyw-003 | implementation | Icon and branding | Create tiwaz rune SVG icon (256x256px) for Activity Bar and Marketplace. Configure package.json metadata: displayName, description, publisher, categories, keywords, license, repository | US-VSCE-sxyw-005 | vscode-extension | quinotospec-vscode/media/icon.svg, quinotospec-vscode/media/tiwaz.svg | S | P2 | TSK-VSCE-sxyw-001 | [ ] |
| TSK-VSCE-sxyw-004 | implementation | Activity Bar container | Register Activity Bar container in package.json contributes.viewsContainers.activitybar with id "quinotospec", title "QuinotoSpec", and icon path | US-VSCE-sxyw-001 | vscode-extension | quinotospec-vscode/package.json | S | P1 | TSK-VSCE-sxyw-002, TSK-VSCE-sxyw-003 | [ ] |
| TSK-VSCE-sxyw-005 | implementation | Proposal Tree View | Implement ProposalTreeView class with TreeDataProvider interface. Parse proposals from .quinoto-spec/proposals/, extract metadata (name, status, date), group by status, show icons. Handle click to open proposal.md | US-VSCE-sxyw-001 | vscode-extension | quinotospec-vscode/src/views/ProposalTreeView.ts | L | P1 | TSK-VSCE-sxyw-004 | [ ] |
| TSK-VSCE-sxyw-006 | implementation | File watcher | Implement ArtifactWatcher using chokidar to detect changes in .quinoto-spec/. Trigger TreeView refresh on changes. Debounce events (< 1s) to prevent CPU spikes. Proper dispose on deactivation | US-VSCE-sxyw-004 | vscode-extension | quinotospec-vscode/src/state/ArtifactWatcher.ts | M | P1 | TSK-VSCE-sxyw-002 | [ ] |
| TSK-VSCE-sxyw-007 | implementation | Status Bar indicator | Implement StatusBarManager that reads adoption level (1-4) from .quinoto-spec/ files and output_language from config.yaml. Show icon + level + language. Color by level. Click opens config.yaml. Auto-update on changes | US-VSCE-sxyw-002 | vscode-extension | quinotospec-vscode/src/statusBar/StatusBarManager.ts | M | P2 | TSK-VSCE-sxyw-002, TSK-VSCE-sxyw-006 | [ ] |
| TSK-VSCE-sxyw-008 | implementation | Command Palette (10 commands) | Register 10 commands in package.json and src/commands/QuinotoSpecCommands.ts: init, help, createProposal, createUserStories, createTasks, applyTask, markDone, review, validate, updateChangelog. Each executes workflow and shows feedback | US-VSCE-sxyw-003 | vscode-extension | quinotospec-vscode/src/commands/QuinotoSpecCommands.ts, quinotospec-vscode/package.json | L | P1 | TSK-VSCE-sxyw-002 | [ ] |
| TSK-VSCE-sxyw-009 | implementation | Notifications system | Implement notification system for key events: project detection, proposal created, proposal completed, errors. Non-intrusive messages. "Don't show again" option. Output channel for logs. Click opens relevant file | US-VSCE-sxyw-010 | vscode-extension | quinotospec-vscode/src/notifications/NotificationManager.ts | M | P2 | TSK-VSCE-sxyw-006, TSK-VSCE-sxyw-008 | [ ] |
| TSK-VSCE-sxyw-010 | test | Unit tests | Implement unit tests with Vitest for ProposalTreeView (parsing, grouping, icons), ArtifactWatcher (change detection), StatusBarManager (level/language detection), and commands (execution, errors). Mock VS Code API. Target 80%+ coverage | US-VSCE-sxyw-009 | vscode-extension | quinotospec-vscode/test/*.test.ts | L | P1 | TSK-VSCE-sxyw-005, TSK-VSCE-sxyw-006, TSK-VSCE-sxyw-007, TSK-VSCE-sxyw-008 | [ ] |
| TSK-VSCE-sxyw-011 | implementation | Build and package | Configure esbuild for bundling with minification and source maps. Build generates dist/extension.js < 5MB. Script npm run package generates .vsix. .vscodeignore excludes node_modules/, test/, src/ | US-VSCE-sxyw-007 | vscode-extension | quinotospec-vscode/esbuild.js, quinotospec-vscode/package.json | M | P1 | TSK-VSCE-sxyw-010 | [ ] |
| TSK-VSCE-sxyw-012 | documentation | README and docs | Create comprehensive README.md with sections: What is QuinotoSpec?, Features, Installation, Getting Started, Usage, Requirements, Troubleshooting, Contributing, License. Include 3 screenshots (sidebar, status bar, command palette) and animated GIF | US-VSCE-sxyw-008 | vscode-extension | quinotospec-vscode/README.md | M | P2 | TSK-VSCE-sxyw-011 | [ ] |
| TSK-VSCE-sxyw-013 | test | Multi-platform testing | Manual testing on Windows 10/11, macOS (Intel + Apple Silicon), and Linux (Ubuntu, Fedora). Verify paths normalized with path.join. Verify commands compatible with PowerShell, Bash, Zsh. Verify UTF-8 encoding and LF line endings. Complete testing checklist per OS | US-VSCE-sxyw-006 | vscode-extension | quinotospec-vscode/TESTING-CHECKLIST.md | M | P2 | TSK-VSCE-sxyw-011 | [ ] |
| TSK-VSCE-sxyw-014 | deployment | Marketplace publishing | Create publisher account on VS Code Marketplace. Generate PAT. Run vsce login and vsce publish. Verify extension visible at marketplace URL. Verify metadata correct (name, description, icon, categories, tags). Verify installation works | US-VSCE-sxyw-005 | vscode-extension | quinotospec-vscode/package.json | S | P1 | TSK-VSCE-sxyw-012, TSK-VSCE-sxyw-013 | [ ] |
| TSK-VSCE-sxyw-015 | infrastructure | CI/CD pipeline | Create .github/workflows/ci.yml with test matrix (Node 18/20, ubuntu/windows/macos). Add linting, coverage report, and build steps. Create .github/workflows/release.yml for auto-publish on tag v*. Configure secrets: VSCE_PAT | US-VSCE-sxyw-009 | vscode-extension | quinotospec-vscode/.github/workflows/ci.yml, quinotospec-vscode/.github/workflows/release.yml | M | P2 | TSK-VSCE-sxyw-010, TSK-VSCE-sxyw-014 | [ ] |

**Total:** 15 tasks, ~75 hours (~3 weeks full-time)

---

## Execution Order

### Sprint 1 (Week 1): Core Foundation
1. TSK-VSCE-sxyw-001 → Project setup
2. TSK-VSCE-sxyw-002 → Extension entry point
3. TSK-VSCE-sxyw-003 → Icon and branding
4. TSK-VSCE-sxyw-004 → Activity Bar container
5. TSK-VSCE-sxyw-005 → Proposal Tree View
6. TSK-VSCE-sxyw-006 → File watcher

### Sprint 2 (Week 2): Features
7. TSK-VSCE-sxyw-007 → Status Bar indicator
8. TSK-VSCE-sxyw-008 → Command Palette (10 commands)
9. TSK-VSCE-sxyw-009 → Notifications system
10. TSK-VSCE-sxyw-010 → Unit tests

### Sprint 3 (Week 3): Polish and Release
11. TSK-VSCE-sxyw-011 → Build and package
12. TSK-VSCE-sxyw-012 → README and docs
13. TSK-VSCE-sxyw-013 → Multi-platform testing
14. TSK-VSCE-sxyw-014 → Marketplace publishing
15. TSK-VSCE-sxyw-015 → CI/CD pipeline

---

## Priority Legend
- **P1:** Must have (MVP blockers)
- **P2:** Should have (important but not blocking)
- **P3:** Nice to have (can defer)

## Estimate Legend
- **S:** 2-4 hours
- **M:** 4-8 hours
- **L:** 8-16 hours
