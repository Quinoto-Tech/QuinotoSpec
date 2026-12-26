---
name: quinotospec-blood-bond-monitor
description: Detects inactivity and activates Blood-Bond proactively
---

# Skill: QuinotoSpec Blood-Bond Monitor

Monitors project activity and detects when the user needs a proactive suggestion.

## Responsibility

1. **Detect inactivity**: If >=14 days have passed since the last changelog entry
2. **Generate passive reminder**: Show suggestions without interrupting the flow
3. **Do not bother**: If there is recent activity, show nothing

## Monitoring Algorithm

### Step 1 — Check Changelog
1. Run `python3 agent-dist/skills/quinotospec-contract/contract.py changelog --root . --json`.
2. Use the last normalized entry, regardless of whether it is v1 or v2.
3. Calculate days since last activity

### Step 2 — Evaluate Inactivity
```
IF: days_since_last_activity >= 14
THEN: inactive = true
IF: days_since_last_activity >= 7 AND days_since_last_activity < 14
THEN: warning = true
IF: days_since_last_activity < 7
THEN: active = true
```

### Step 3 — Actions by State

#### State: Inactive (>=14 days)
1. Run `quinotospec-blood-bond-analyzer --force`
2. Run `quinotospec-blood-bond-predictor --force`
3. Show passive reminder:

```
🩸 **Blood-Bond: Hey!** It's been {N} days since there was activity in the project.

Most recent proposal: {name}
Want me to suggest what to do next?

{display 3 suggestions}
```

#### State: Warning (7-13 days)
- Do not show anything automatically
- Only log in internal logs

#### State: Active (<7 days)
- Do nothing

## Integration with Apply

This skill should be invoked:
1. **After `@quinotospec.apply`** - post-completion check
2. **After any workflow that modifies state**

## Output

If inactive, generates `.quinoto-spec/blood-bond/reminder.md` with the formatted message.

## Flags

| Flag | Description |
|------|-------------|
| `--check-only` | Only check state without showing reminder |
| `--force` | Force reminder even if active |
| `--days` | Set inactivity threshold (default: 14) |

## Example Output (check-only)

```json
{
  "status": "inactive",
  "days_since_activity": 18,
  "last_proposal": "legacy-auth-refactor",
  "last_task": "TSK-AUTH-005",
  "should_remind": true
}
```
