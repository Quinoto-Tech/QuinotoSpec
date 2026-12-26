---
name: quinotospec-sprint-plan
description: Generates the optimal sprint plan based on current state, priorities and estimates
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.sprint-plan` command delegates here by file.

This workflow analyzes the project state and generates a Sprint Plan proposal for the team.

**Required Parameters:**
- `SPRINT_ID`: Sprint identifier (e.g. `1`)

---

## Step 1 — Validate configuration

1. Verify that `.quinoto-spec/sprints/base-config.yml` exists. If not → run `@quinotospec.sprints.init`.
2. Verify that `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/sprint-config.yml` exists. If not → run `@quinotospec.sprint.create`.
3. Read both configuration files.

---

## Step 2 — Real capacity calculation

Based on the union of `base-config.yml` and `sprint-config.yml`:

1. Calculate the total sprint capacity:
   - If `average_velocity_points` has a value → use it directly.
   - If not → calculate: `sum(each member's availability) × sprint business days × load factor` (assume ~5 points/day per full-time developer).
2. Report: *"Calculated capacity: [N] points for [N] weeks with [N] team members."*

---

## Step 3 — Read current state

- Read `PROJECT_STATUS.md` if it exists.
- Scan `.quinoto-spec/proposals/` to identify all active proposals and their completion percentage.
- For each active proposal, list pending user stories and their tasks with priority and estimate.

---

## Step 4 — Select items for the sprint

- Prioritize in this order:
    1. Tasks from proposals listed in `proposal_priority` (in the specified order).
    2. P1 tasks from proposals in 🟢 (In Progress) state not listed above.
    3. P1 tasks from proposals in 🟡 (Proposed) state not listed above.
    4. P2 tasks if capacity remains.
- Respect **Dependencies** declared in task files.
- When assigning tasks, consider each team member's `role`, `allowed_components` and `component_owner`.
- Do not exceed the total capacity calculated in Step 2.

---

## Step 5 — Generate Sprint Plan

Generate the file `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/sprint-plan.md` with the following format:

```markdown
# 🏃 Sprint Plan — {{sprint_id}}: {{sprint_name}} ([Start date] to [End date])

**Team:** [N] members | **Total capacity:** [N] points | **Committed points:** [N] points

## 📋 Sprint Items

| ID | Story | Task | Type | Component | Estimate | Points | Assigned to | Proposal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TSK-XXX-001 | US-XXX-001 | [Title] | Backend | [component_name] | M | 3 | [name] | [slug] |

## 🎯 Sprint Goal
[1-2 sentence description of what is expected to be achieved by the end of the sprint]

## ⚠️ Identified Risks
- [Risk 1 and suggested mitigation]
```

---

## Step 6 — Update Changelog

Once the sprint plan is generated, you MUST execute the `quinotospec-update-changelog` skill.

- **Action Title**: Sprint Plan Generated
- **Summary**: Generated sprint plan in `.quinoto-spec/sprints/sprint-{{SPRINT_ID}}/sprint-plan.md` with [N] tasks, [N] committed points out of [N] available. Team: [N] members.

---

**Next step (optional):** If there are multi-service proposals, use `@quinotospec.distribute` to distribute them to the corresponding sub-projects.
