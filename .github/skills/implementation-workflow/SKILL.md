---
name: implementation-workflow
description: "Implement Python changes from a clear design by inspecting prior art, making cohesive typed edits, preserving behavior, updating docs and tests, and validating the result."
argument-hint: "Describe the designed feature, fix, refactor, or implementation task."
---

# Implementation Workflow

Use this skill after the behavior and boundaries are understood, or for a small change whose design is already obvious.

## Procedure

1. Inspect the worktree and read all directly affected files, callers, tests, documentation, and dependency configuration.
2. Confirm the exact contract, invariants, compatibility requirements, and acceptance criteria before editing.
3. Search for existing helpers, abstractions, naming patterns, and tests to reuse.
4. Implement the smallest cohesive change in the correct module boundary.
5. Keep types, names, error handling, side effects, and state transitions explicit.
6. Update directly related docstrings, user documentation, generated-reference sources, and examples.
7. Add or update tests for normal behavior, meaningful branches, boundaries, failures, and regressions.
8. Run the smallest relevant formatter, linter, type checker, and targeted tests. Escalate to broader validation when the change affects shared behavior.
9. Inspect command output and fix failures rather than masking them.
10. Review the final diff for unrelated edits, accidental API changes, stale documentation, missing tests, and temporary files.

## Implementation rules

- Make precise, surgical changes and preserve unrelated work in a dirty worktree.
- Do not use destructive version-control commands or rewrite existing history.
- Do not add dependencies unless the dependency manifest requires it and the dependency is necessary.
- Do not use broad exception catches, silent fallbacks, speculative abstractions, or unnecessary casts to force a result.
- Keep changes type-safe and consistent with established module, import, naming,
  and documentation conventions.
- Make behavior changes intentional, observable, documented, and tested.
- Clean up temporary instrumentation and generated scratch files before completion.

## Completion checklist

1. The requested behavior is implemented at the correct boundary.
2. Existing behavior outside the request is preserved.
3. Public contracts, docstrings, comments, and documentation are accurate.
4. Tests cover the changed and newly reachable paths.
5. Relevant validation commands pass, or failures are explicitly reported with their cause and remaining impact.
