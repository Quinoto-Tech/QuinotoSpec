---
name: quinotospec-sprints-init
description: Initializes the project's sprint configuration structure
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.sprints-init` command delegates here by file.

This workflow sets up the base sprint structure for the project.

---

## Step 1 — Create folder structure

1. Check if `.quinoto-spec/sprints/` exists.
2. If not, create it.

---

## Step 2 — Create base configuration

Check if `.quinoto-spec/sprints/base-config.yml` exists:

### A. If the file does NOT exist:
- Create it with the reference schema (values set to `null` or empty).
- **STOP EXECUTION IMMEDIATELY**.
- **Notify the user**: "The base configuration file `.quinoto-spec/sprints/base-config.yml` has been created. Please complete it with the team definition and capacities before attempting to run this workflow again."

### B. If the file exists:
Verify that it has valid data (`team` not empty and `average_velocity_points` is not `null`).

- **IF IT HAS `null` OR EMPTY VALUES**:
  - **STOP EXECUTION IMMEDIATELY**.
  - **Notify the user**: "The file `.quinoto-spec/sprints/base-config.yml` contains incomplete values. Please make sure to define at least one team member and the average velocity before continuing."

- **IF IT HAS VALID DATA**:
  - Notify the user: "Base sprint configuration verified. File: `.quinoto-spec/sprints/base-config.yml`"
  - **MANDATORY Final Instruction (Changelog):** You MUST execute the `quinotospec-update-changelog` skill.
    - **Action Title**: Sprints Initialized
    - **Summary**: Verified/initialized base sprint configuration in `.quinoto-spec/sprints/base-config.yml` with team and average velocity defined.

---

## `base-config.yml` Schema

```yaml
# Team capacity (Base)
team:
  - name: ""
    role: ""          # Backend | Frontend | FullStack | DevOps | QA
    availability: 1.0
    allowed_components: []  # e.g.: ["api", "ui"]
    component_owner: ""     # Assignment priority

# Size to points conversion
points_per_size:
  XS: 1
  S: 2
  M: 3
  L: 5
  XL: 8

average_velocity_points: null
```

**Next step:** Use `@quinotospec.sprint.create` to create individual sprints.
