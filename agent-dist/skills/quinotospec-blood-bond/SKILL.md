---
name: quinotospec-blood-bond
description: Analyzes work patterns and proactively predicts next actions
---

> **Source of truth:** this skill contains the canonical prompt; the `/quinotospec.blood-bond` command delegates here by file.

# Skill: Blood Bond

Blood-Bond analyzes your work history and predicts what you need to do next, proactively suggesting actions when it detects inactivity.

---

## Concept

Blood-Bond forms a "blood bond" with your work pattern:
- Learns your work sequences (AUTH → REWA → INTE)
- Detects your speed and rhythm
- Predicts what comes next
- Proactively alerts you when you've been inactive for too long

## Architecture

The 4 entrypoints (`blood-bond`, `-analyzer`, `-predictor`, `-monitor`) share `agent-dist/lib/quinotospec_common.py` (`resolve_root`, `load_contract_module`); each only contributes its CLI and domain logic. Do not copy helpers: reuse the common module.

---

## Commands

| Command | Description |
|---------|-------------|
| `@quinotospec.blood-bond` | Full analysis + suggestions |
| `@quinotospec.blood-bond --suggest` | Generate suggestions only |
| `@quinotospec.blood-bond --profile` | Show your work profile only |
| `@quinotospec.blood-bond --alerts` | Stagnation alerts only |

---

## Execution Flow (--suggest)

### Step 1 — Invoke Analyzer
Run skill `quinotospec-blood-bond-analyzer`:
- Reads changelog, prefix registry, proposals, tasks
- Generates `.quinoto-spec/blood-bond/analysis.json`

### Step 2 — Invoke Predictor
Run skill `quinotospec-blood-bond-predictor`:
- Takes `analysis.json`
- Applies prediction rules
- Generates `.quinoto-spec/blood-bond/suggestions.md`

### Step 3 — Display Results
Read `suggestions.md` and present suggestions to the user:

```
🩸 **Blood-Bond: Predictions**

🔥 **Continue with AUTH** (85% confidence)
60% of your work is in AUTH. You have 3 pending tasks.
→ `@quinotospec.apply TSK-AUTH-003`

🔥 **Prepare REWA** (70% confidence)
Typical sequence: AUTH → REWA
→ Prepare context for reward system

⚠️ **Stagnation**: `legacy-auth` no progress in 18 days
```

### Step 4 — Ready Actions
For each suggestion, offer the ready command:
- "Run: `@quinotospec.apply TSK-AUTH-003`"
- "Run: `@quinotospec.create-proposal reward-system`"

---

## Execution Flow (--profile)

Shows profile statistics only:
- Most active day
- Main area
- Typical speed
- Context switch rate
- Total completed

---

## Execution Flow (--alerts)

Shows stagnation alerts only:
- Proposals with no progress for >=14 days
- Blocked stories
- Orphan tasks

---

## Auto-Activation (Proactivity)

Blood-Bond activates automatically when it detects inactivity:

1. **Trigger**: Any `@quinotospec` command executed after >=14 days of inactivity
2. **Action**: Generates suggestions and displays a passive reminder
3. **Goal**: Remind without interrupting

---

## Generated Files

```
.quinoto-spec/blood-bond/
├── analysis.json     # Raw analysis data
├── suggestions.md    # Formatted predictions
└── reminder.md       # Reminder message (if inactive)
```

---

## Cold Start

If the project has fewer than 5 changelog entries:
- Blood-Bond operates in limited mode
- Basic suggestions only
- Message: "I need more history for accurate predictions"

---

## Session Example

```
👤: @quinotospec.blood-bond
🤖: 🩸 **Blood-Bond: Full Analysis**

📊 **Your Profile**
- Last activity: 3 days ago
- Main area: AUTH (60%)
- Speed: 3 tasks/session

🔥 **Suggestions**
1. Continue with AUTH — `@quinotospec.apply TSK-AUTH-003`
2. Prepare REWA for later
3. Review `billing-migration` (P1 no progress)

⚠️ **Alerts**: None (project active)

👤: @quinotospec.blood-bond --alerts
🤖: 🩸 **Blood-Bond: Alerts**

⚠️ `legacy-auth-refactor` no progress in 18 days
   40% completed — Blocked or abandoned?

💡 Suggestion: `@quinotospec.apply TSK-AUTH-007` to continue
```


## Architecture (4 entrypoints, shared code)

The 4 skills `quinotospec-blood-bond{,-analyzer,-predictor,-monitor}` are **entrypoints with different triggers** over the same implementation; they are not duplicated features:

| Entrypoint | Responsibility |
|---|---|
| `quinotospec-blood-bond` | Orchestrates (`--suggest`, `--profile`, `--alerts`) |
| `-analyzer` | Builds `.quinoto-spec/blood-bond/analysis.json` |
| `-predictor` | Applies rules and generates `suggestions.md` |
| `-monitor` | Detects inactivity and decides `should_remind` |

`resolve_root()` and `load_contract_module()` live in `agent-dist/lib/quinotospec_common.py`; each entrypoint only contributes its CLI and domain logic. If you add a fifth entrypoint, reuse that module — do not copy helpers.
