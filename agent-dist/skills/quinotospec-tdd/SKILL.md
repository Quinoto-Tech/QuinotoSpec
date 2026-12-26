---
name: quinotospec-tdd
description: Use before writing production code to apply TDD with RED-GREEN-REFACTOR cycle and verifiable evidence.
---

# Skill: QuinotoSpec TDD

## Iron Law

**Do not write production code without first observing a minimal test that fails for the expected reason.**

A documentation, configuration or migration task may omit TDD only when the change does not alter executable behavior. In that case, record the justification and use an appropriate verification.

## RED-GREEN-REFACTOR

1. **RED**: write a minimal test for the required behavior and run it. Save the command, output and reason for failure.
2. **GREEN**: implement only what is necessary to make the test pass. Do not add future capabilities.
3. **REFACTOR**: improve names, structure and duplication without changing behavior. Run the affected tests again.
4. Run the relevant suite and record the result.

## Minimum evidence

```text
Test: <path:test>
Command: <command>
RED result: failed because <expected reason>
GREEN command: <command>
GREEN result: passed
Suite: <command and result>
```

A test that fails due to a broken import, invalid configuration or environment error does not count as a valid RED. Fix the scaffolding and re-observe the functional failure.

## Verifiable record

Save a JSON record in `.quinoto-spec/evidence/{{TASK_ID}}/tdd.json` with `schema_version`, `task_id`, `recorded_at`, `expected_failure`, `observed_failure` and the `red`, `green` and `suite` blocks. Each block includes `command`, `status`, `exit_code` and `output`.

```bash
python3 -B agent-dist/skills/quinotospec-rules-enforce/evidence_validate.py validate \
  --root . --kind tdd --task-id {{TASK_ID}} --require --json
```

The validator checks structure, types, exit codes and freshness; it does not run the command for you. A stale record or a RED with exit code `0` blocks.

## Application matrix

| Change | TDD | Minimum evidence |
|---|---:|---|
| Production logic | Mandatory | Test fails before and passes after |
| API or integration | Mandatory | Contract or regression test |
| Bug | Mandatory | Regression test that reproduces the bug |
| Documentation | Optional | Link, syntax and rendering review |
| Configuration | Conditional | Configuration test or deterministic validation |
| Migration | Mandatory | Migration test and preserved data |

## Rationalizations

| Rationalization | Why it is invalid |
|---|---|
| "The change is trivial" | Trivial bugs also need regression. |
| "I already know the code" | The test documents behavior and reveals assumptions. |
| "It's hard to test that" | Reduce the scope or use a test at the right boundary. |
| "I'll write the test later" | Without RED there is no proof that the test guided implementation. |
| "The full suite takes too long" | Run the focused test first and the full suite at the end. |
| "The failure isn't from the change" | Reproduce the failure and demonstrate the baseline. |
| "The mock covers everything" | A mock does not demonstrate integration; use real boundaries where possible. |
| "Documentation doesn't need tests" | Validate links, examples and executable commands. |
| "The code works on my machine" | Evidence must reproduce the result in the project environment. |
| "I'll refactor later" | Refactor with the suite green, not as hidden debt. |
| "The error is in the test" | Investigate the cause before changing the expectation. |
| "A manual test suffices" | Future regressions need a repeatable automated test. |

## Red Flags

1. Implementing before creating the test.
2. Not preserving the RED output.
3. Making the test pass without touching production.
4. Using `skip`, `xfail` or mocks to hide the failure.
5. Changing expectations to accommodate incorrect implementation.
6. Running only the full suite without focusing on risk.
7. Not detecting the project's test runner.
8. Claiming coverage without command and result.
9. Testing an existing implementation instead of behavior.
10. Mixing broad refactoring with the fix.
11. Ignoring environment errors and calling them regression.
12. Marking the task completed without fresh evidence.

## Verification checklist

- [ ] The test describes observable behavior.
- [ ] The RED fails for the expected reason.
- [ ] The minimal implementation makes the test pass.
- [ ] No out-of-scope changes were introduced.
- [ ] Focused tests pass.
- [ ] The relevant suite passes.
- [ ] Refactoring preserves behavior.
- [ ] Evidence is recorded for review.

## When you don't know how to test

1. Reduce the case to the smallest boundary: input, transformation and output.
2. Separate the failing behavior from the infrastructure needed to run it.
3. Test the nearest public boundary first.
4. If the problem is concurrency, timing or process, use a fake with explicit control.
5. If no testable boundary exists, pause and propose the necessary design change.

## Integration with debugging

When a test fails after several attempts, switch to `quinotospec-debug`. Do not apply an intuitive patch: record hypotheses, experiments and root cause before modifying production.

## References

- `testing-anti-patterns.md`
- `examples/tdd-typescript.md`
- `examples/tdd-python.md`
- `examples/tdd-rust.md`
