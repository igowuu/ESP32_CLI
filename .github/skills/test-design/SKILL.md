---
name: test-design
description: "Design comprehensive pytest coverage for Python code by enumerating branches, boundaries, state transitions, failures, integrations, and observable contracts."
argument-hint: "Describe the code path, behavior, or change that needs test coverage."
---

# Test Design

Use this skill when creating or reviewing tests. Test observable contracts and invariants rather than implementation details.

## Coverage model

Before writing tests, enumerate:

- normal success paths;
- every meaningful conditional branch;
- empty and singleton inputs;
- minimum, maximum, boundary, and just-outside-boundary values;
- repeated calls, ordering, warm-up, reset, and state transitions;
- valid and invalid types or values at public boundaries;
- expected exceptions, messages, and failure side effects;
- optional values and absent data;
- deterministic behavior across equivalent input orderings;
- external I/O, persistence, clock, randomness, and network outcomes;
- interactions among collaborators, priorities, callbacks, and event handlers.

Do not chase arbitrary line coverage. Cover every behaviorally distinct path and state transition, then add boundary cases that can violate an invariant.

## Test structure

- Use pytest and mirror the source package structure in test directories.
- Name test files after the unit under test.
- Name tests after observable behavior, such as `test_returns_empty_result_when_no_records_match`.
- Keep each test focused on one contract. Arrange inputs, perform the action, and assert the result and relevant side effects.
- Use descriptive fixtures for reusable setup. Keep fixture scope as narrow as possible and avoid shared mutable state.
- Prefer small deterministic builders for repeated domain values.
- Use parameterization for genuinely equivalent cases with different inputs.
- Use `pytest.approx` for floating-point values where exact equality is not the contract.
- Assert public results, emitted records, state changes, and exception types rather than private attributes.

## Isolation and doubles

- Keep unit tests independent of network services, real clocks, random sources, and machine-specific filesystem locations.
- Use fakes, stubs, or mocks only at meaningful integration boundaries.
- Verify important calls, arguments, ordering, and failure propagation when a collaborator is part of the contract.
- Do not over-mock internal implementation details; tests should survive a behavior-preserving refactor.

## Regression and review

- Add a regression test for every fixed bug unless the behavior is impossible to express meaningfully in a test.
- Test both the reported failure and the nearest valid behavior.
- Review tests for false positives, vacuous assertions, untested branches, and accidental dependence on test order.
- Run targeted tests first, then the relevant suite and type or lint checks.
