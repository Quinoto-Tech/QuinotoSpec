# Testing anti-patterns

## Mocking behavior instead of real integration

**Symptom**: all tests pass because each dependency returns the expected value.

**Problem**: the mock does not demonstrate that the real code integrates correctly.

**Fix**: use the public boundary, a real fixture or an integration contract for the critical test. Keep mocks only at unavoidable external boundaries.

## Test that only tests the test

**Symptom**: the test passes even if the function changes or disappears.

**Problem**: it asserts an internal implementation without behavior.

**Fix**: test observable inputs, outputs and errors. Avoid reading private paths or internal state.

## Excessive mocking

**Symptom**: the object under test is surrounded by mocks with extensive configuration.

**Problem**: the test couples to the graph and fails on irrelevant refactors.

**Fix**: reduce the number of mocked boundaries and prefer small real data.

## Interdependent tests

**Symptom**: a test needs another test to run first or depends on suite order.

**Problem**: the result depends on shared state.

**Fix**: create fixtures and cleanup per test; do not use `only`, `skip` or implicit ordering.

## Slow tests

**Symptom**: the suite takes minutes waiting for network, disk or real processes.

**Problem**: the team avoids running the suite and failures arrive late.

**Fix**: separate unit tests from integration tests, use controlled dependencies and clearly mark each test's scope.

## Flaky tests

**Symptom**: the same commit fails and passes without changes.

**Problem**: signal and external order contaminate the result.

**Fix**: eliminate unseeded randomness, wait for real conditions and record the command that reproduces the failure.

## Over-testing implementation

**Symptom**: changing a private name breaks many tests.

**Problem**: the public contract is not separated from the detail.

**Fix**: test behavior, avoid assertions on internal calls and maintain a minimal separation point when necessary.

## Test without acceptance criteria

**Symptom**: the test asserts that it "works" without a concrete condition.

**Problem**: any result can be justified after the fact.

**Fix**: write the acceptance criteria first and translate it to a verifiable input, output and error.

## Checklist

- [ ] The test fails without the implementation.
- [ ] The failure corresponds to the required behavior.
- [ ] The test does not depend on order.
- [ ] Time and external resources are controlled.
- [ ] The test survives an internal refactor.
- [ ] There is evidence of the executed command.
