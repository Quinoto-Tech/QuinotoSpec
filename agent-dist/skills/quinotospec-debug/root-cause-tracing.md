# Root cause tracing

## Flow

1. Draw the path from input to symptom.
2. Mark the first point where value, state or control deviates.
3. Trace backward who introduces the incorrect value.
4. Follow the call to the boundary that can fix it.
5. Fix that boundary and observe if the symptom disappears without further patches.

## Questions

- What value should exist and what exists instead?
- Who transforms it correctly for the last time?
- What shared state changed before the failure?
- Is the first deviation before the stack trace?
- Does the error depend on order, time, process or external data?

## Evidence

| Point | Expected value | Observed value | Source |
|---|---|---|---|
| Input | | | |
| First incorrect boundary | | | |
| Root cause | | | |
| Symptom | | | |

Do not fix the first stack frame that appears if it only shows where the symptom fires.
