# Condition-based waiting

## Principle

Wait for an observable condition, not an arbitrary time.

## Pattern

```text
while ! observable_condition:
  check state
  wait controlled_interval
  if timeout:
    fail with context
```

## Application

- Use deadlines so timeout is an explicit decision.
- Read state from a source that represents the result.
- Avoid aggressive polling that saturates the process.
- Include the last observed state in the error.
- For concurrency, use locks, signals or barriers when the system supports them.

## Comparison

| Approach | Risk |
|---|---|
| `sleep(100ms)` | Depends on machine speed. |
| Polling with deadline | May wait too long if it never occurs. |
| Condition + timeout | Exposes progress and a bounded failure. |

## Testing

Inject the clock or wait dependency and test success, timeout and retries without actually waiting.
