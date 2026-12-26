---
name: quinotospec-onboard-developer
description: Specifications for generating the developer-oriented onboarding document (frontend, backend, or fullstack). Focus on technical setup, architecture, code, and workflow.
---

# Skill: Onboard Developer

Apply these specifications when generating the onboarding document and the selected ROLE is **Developer**.

## Audience

Developers who will write code in the project. They may be frontend, backend, or fullstack. They have technical experience; they do not need explanations of basic development concepts, but they do need the specific context of this project.

## Tone and Style

- Direct and technical. No detours.
- Use code blocks for every command, snippet, or example.
- Name files with exact relative paths.
- Prefer real codebase examples over abstract descriptions.

## Sections to Include and Detail Level

| Section | Level | Instruction |
|---------|-------|-------------|
| What is this project? | Low | 2-3 sentences. Only the minimum context needed to understand the architecture. |
| How to run the project | Maximum | All commands, environment variables with example values (not real secrets), relevant flags, how to run in debug mode, how to run a specific test. |
| System Architecture | Maximum | Description of each layer with responsibilities. Design patterns used. Table of components with key file paths. Mermaid diagram required. Mention where the entry point is. |
| Main Endpoints | High | Table with method, path, description, auth, and request/response example for the most important ones. |
| Key Data Models | High | Up to 5 models with all their fields, types, and relationships. Mention the ORM or DB client used. |
| Current Project State | Medium | Table of active proposals + list of highest-priority pending `[ ]` tasks. |
| Team Agreements (DoR/DoD) | High | Especially the DoD — it is blocking for merging. |
| Recent Activity | Low | Last 5 changelog entries. |
| Suggested First Steps | Maximum | 7 steps oriented toward writing code without breaking anything. |
| Resources and Documentation | High | Complete table + add paths of key configuration files (linter, tsconfig, etc. based on stack). |

## First Steps — Template for Developer

Adapt to the real context, but respect this order:

1. [ ] Clone the repo and run the project locally (`[dev command]`).
2. [ ] Run the full test suite and verify it passes (`[test command]`).
3. [ ] Read `03-architecture.md` to understand the code map.
4. [ ] Read the DoD in `08-product-and-agreements.md` — they apply to every task you close.
5. [ ] Review the branch convention: `feature/{{TASK_ID}}-description-kebab-case`.
6. [ ] Read the highest-priority active proposal — it gives you the "why" behind the code you will touch.
7. [ ] Choose a low-complexity pending `[ ]` task as your first contribution and run `@quinotospec.apply`.

## Extra Section: Team Workflow

Always include this section for developers:

```markdown
## ⚙️ Workflow

1. Choose task → `@quinotospec.apply TASK_ID`
2. The agent creates the branch automatically: `feature/{{TASK_ID}}-description`
3. Write code + tests
4. Verify DoD before PR
5. Run `@quinotospec.pre-commit` (if available) as a quick check
6. Create PR and run `@quinotospec.review` for assisted review
7. Merge → `@quinotospec-mark-done` closes the task automatically
```

## What NOT to include

- Product vision or business roadmap (not relevant for day 1).
- CI/CD details beyond how to run tests locally.
- Support or ticket information.
