---
name: quinotospec-debug
description: Use when a test, execution or regression fails to reproduce, locate root cause and fix with evidence.
---

# Skill: QuinotoSpec Debug

## Iron Law

**Do not apply a patch until you have a reproducible hypothesis and evidence identifying the root cause.**

A hotfix without root cause can hide the defect, move the failure or create a second regression.

## Four-phase method

### 1. Reproduce

- Capture the exact command, input, environment and output.
- Reduce the case to a minimal test or fixture.
- Confirm the baseline and failure frequency.
- If you cannot reproduce it, do not change production yet.

### 2. Locate

- Trace the input from the public boundary to the first incorrect value.
- Review logs, stack traces, limits, shared state and external calls.
- Separate the symptom from the point where it originates.
- Use `root-cause-tracing.md` when the flow crosses multiple modules.

### 3. Formulate and test hypotheses

Write a falsifiable hypothesis:

```text
If <condition> is the cause, then <observation> will change upon <experiment>.
```

- Change one variable per experiment.
- Record result, expectation and conclusion.
- Do not mix multiple changes in one experiment.
- After three failed hypotheses, stop local patches and ask whether the architecture or contract is wrong.

### 4. Fix and verify

1. Write or adjust a test that fails due to the root cause.
2. Implement the minimal fix in the responsible layer.
3. Run the focused test, affected suite and quality commands.
4. Add defense in depth only if the boundary needs protection.
5. Record root cause, fix and evidence.

## Verifiable record

Save a JSON record in `.quinoto-spec/evidence/{{TASK_ID}}/debug.json` with `schema_version`, `task_id`, `recorded_at`, `reproduction`, `hypothesis`, `experiment`, `root_cause` and `regression`. Execution blocks include `command`, `status`, `exit_code` and `output`; the regression must end in `passed`.

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate \
  --root . --kind debug --task-id {{TASK_ID}} --require --json
```

The validator checks structure and freshness; it does not by itself prove the command was executed. A hotfix without root cause or regression is blocked.

## Rationalizations

| Rationalization | Correction |
|---|---|
| "The error is obvious" | Reproduce and show the evidence. |
| "I'll change this line and try" | Formulate a hypothesis before the change. |
| "The intermittent test doesn't count" | Investigate state, order and synchronization. |
| "It's an environment problem" | Isolate the environment and test the baseline. |
| "The warning is the cause" | Distinguish warning, symptom and root cause. |
| "Quick patch and move on" | The quick fix may remove the guard and hide the defect. |
| "I'll add the test later" | The regression test precedes the fix. |
| "Three attempts aren't architectural" | Three failed hypotheses trigger architecture review. |

## Red Flags

1. Changing code without reproducing the failure.
2. Applying retries or sleep without explaining the cause.
3. Silencing the test or log that is annoying.
4. Modifying multiple layers in the same attempt.
5. Declaring root cause from an assumption.
6. Deleting the failing test.
7. Ignoring an intermittent failure.
8. Fixing the symptom in the UI without following the flow.
9. Promising the failure cannot recur without data.
10. Leaving the workaround without a regression test.
11. Reporting success just because the error message disappeared.

## When you don't know what to try

- Reduce inputs and dependencies until the failure is deterministic.
- Compare a failing execution with a passing one.
- Use `defense-in-depth.md` to decide where to place validations.
- Use `condition-based-waiting.md` for processes, queues and concurrency.
- If the failure disappears on retry, do not declare it resolved: measure frequency and state.

## Integration with TDD

The bug starts with RED: a regression test that fails due to the defect. If RED is not possible, document why and define minimum evidence before the fix.

## References

- `root-cause-tracing.md`
- `defense-in-depth.md`
- `condition-based-waiting.md`
