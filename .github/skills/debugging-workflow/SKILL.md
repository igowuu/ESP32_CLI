---
name: debugging-workflow
description: "Debug Python failures by reproducing the issue, narrowing the cause, inspecting evidence, preserving invariants, and verifying a minimal root-cause fix."
argument-hint: "Describe the failing behavior, error, or suspected regression."
---

# Debugging Workflow

Use this skill for failing tests, runtime errors, incorrect results, regressions, unexpected state, and environment-dependent behavior.

## Procedure

1. Restate the observed behavior, expected behavior, scope, and failure boundary.
2. Reproduce the issue with the smallest deterministic command or test case.
3. Capture the complete error type, message, traceback, inputs, relevant state, environment, and recent change context.
4. Read the implicated code and its callers, data contracts, tests, and docs before changing anything.
5. Form explicit hypotheses ranked by evidence. Do not patch based only on the first plausible line.
6. Add temporary focused instrumentation or a regression test when the state transition is not observable. Remove temporary diagnostics completely afterward. 
7. Narrow the cause by changing one variable at a time and checking each result.
8. Fix the root cause with the smallest cohesive change. Do not hide the failure with broad catches, silent defaults, retries, or weakened assertions.
9. Add or strengthen a regression test for the observed failure and nearby boundary behavior.
10. Run the smallest targeted validation, then broader relevant checks if the change crosses module boundaries.
11. Review the diff for unrelated edits, stale docs, new error paths, and behavior changes not covered by tests.

## Evidence and invariants

- Trust executable evidence over assumptions. Distinguish observed facts from hypotheses in notes and explanations.
- Inspect values at boundaries: input parsing, conversions, state updates, persistence, event dispatch, and public return values.
- Identify the invariant that should hold before and after the failing operation.
- Check empty, minimum, maximum, repeated, out-of-order, and invalid inputs when they could explain the failure.
- For numerical behavior, verify units, precision, rounding, overflow, and floating-point comparisons.
- For stateful behavior, trace initialization, update order, reset behavior, mutation, and repeated calls.
- For integrations, isolate network, filesystem, clock, randomness, and dependency behavior with deterministic substitutes.

## Error handling

- Catch only exceptions that can be handled meaningfully.
- Preserve the original failure context when re-raising or wrapping.
- Log actionable context without exposing secrets or sensitive data.
- Never turn an error into an empty result or successful response without an explicit, documented contract.

## Completion criteria

A debugging task is complete only when the issue is reproducible or its boundary is documented, the root cause is supported by evidence, the fix preserves intended behavior, a regression test exists where appropriate, and validation passes.
