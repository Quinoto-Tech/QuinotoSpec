---
name: quinotospec-status
description: Generates a Dashboard of the project state
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.status` command delegates here by file.

# Skill: Status

This workflow generates a `PROJECT_STATUS.md` file at the project root that summarizes overall progress, value metrics, and initiative status.

### Execution Instructions:

1. **Proposal Analysis**:
     - Run `python3 agent-dist/skills/quinotospec-contract/contract.py inspect --root . --json`.
     - Scan the `.quinoto-spec/proposals/` directory (active) and `.quinoto-spec/proposals/_archived/` (archived).
     - Classify normalized states: `proposed`, `in_progress`, `completed` and `archived`.
     - Extract priority, complexity, prefix and canonical ID from each `proposal.md`.
     - Record total count: active vs archived.
     - Read `**Discovery Date:**` in `.quinoto-spec/discovery/01-stack-profile.md`. If more than 30 days have passed since that date → mark it as an alert in the `🚨 Alerts and Blockers` section with the message: *"⏰ The discovery is [N] days old. Consider running `@quinotospec.refresh-discovery`."*

2. **Progress and Velocity Calculation**:
     - Use the contract snapshot to count `completed`, `pending`, `in_progress`, `blocked` and `unknown` states; do not interpret tables manually.
     - For each active proposal, find primary `*_tasks.md` files; exclude `all_tasks.md` from the count.
     - Run `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json` and filter by date to estimate team velocity.

3. **Value Metrics**:
     - Run `@quinotospec.changelog-view --json` to get all entries.
     - Sum all `Human Time` saved values for a total "AI-Generated Value". If the field doesn't exist in some entry, record `N/A` and continue without interrupting the process.

4. **Alerts and Blockers**:
     - Run `@quinotospec.changelog-view --days 14 --json` to detect inactivity.
     - Identify active proposals with no changelog changes in the last 14 days.
     - Detect stories with all tasks pending (`[ ]`) and no progress.
     - Detect proposal conflicts registered with `⚠️ Conflictos Detectados:`.

5. **Artifact State per Proposal (Artifact DAG)**:
     - For each active proposal, invoke skill `quinotospec-artifact-engine --status --change {{slug}}`.
     - Include a `## 🔀 Artifact State` section in the dashboard with the state table (done/ready/blocked) for each proposal.
     - Highlight `ready` artifacts as suggested immediate actions.
     - If the schema doesn't exist, show: `Schema not found — run @quinotospec.schema-fork to create one.`

6. **Valhalla Priority (Valkyrie)**:
     - Run `python3 agent-dist/skills/quinotospec-valkyrie/rank.py --root . --json`.
     - Include a `## 🏆 Valhalla Priority` section in the dashboard with the ranked table (`#`, Proposal, Score, Impact, ΔS, Conflicts, Next Action) returned by Valkyrie.
     - If Valkyrie reports `cycle_detected: true`, highlight the blocker as a **BLOCKING** alert also in `## 🚨 Alerts and Blockers`.
     - If there are no active proposals or `.quinoto-spec/proposals/` doesn't exist, omit the section with the note: `No active proposals to rank.`

7. **Recent Activity**:
     - Run `@quinotospec.changelog-view --limit 5` to get the last 5 changes.
     - Display in the `## 🕐 Recent Activity` section.

8. **Methodology Health**:
     - Verify the existence and content of the following artifacts:
         - ✅/❌ `.quinoto-spec/discovery/` exists and has the 8 expected files.
         - ✅/❌ `08-product-and-agreements.md` has content beyond headings.
         - ✅/❌ `.quinoto-spec/prefix-registry.md` is up to date and without duplicates.
         - ✅/❌ `.quinoto-spec/schema.yaml` exists and is valid.
         - ✅/❌ `python3 agent-dist/skills/quinotospec-contract/contract.py validate --root . --strict` passes without errors.

9. **Suggested Next Steps** (Blood-Bond):

10. **Dashboard Generation**:
    - Create or update `PROJECT_STATUS.md` with the following sections in order:
        - `# 📊 Project Dashboard`
        - `## 📈 Executive Summary` (Saved Value Metrics + velocity)
        - `## 🔀 Artifact State` (DAG state table per active proposal)
        - `## 🏆 Valhalla Priority` (Proposal ranking via Valkyrie)
        - `## 🗺️ Roadmap and Initiative Status` (Active proposals table + archived counter)
        - `## 🚨 Alerts and Blockers` (stalled proposals, detected conflicts)
     - `## 🛠️ Methodology Health` (explicit checks with ✅/❌)
     - `## 🕐 Recent Activity` (Last 5 changes via `@quinotospec.changelog-view --limit 5`)
     - `## ⏭️ Suggested Next Steps` (Top 3 recommended actions)

**MANDATORY Final Instruction (Changelog):**
Once the dashboard is generated, you MUST execute the `quinotospec-update-changelog` skill.
- **Action Title**: Dashboard Updated
- **Summary**: Generated/updated `PROJECT_STATUS.md` file with current project metrics and state.
