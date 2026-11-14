---
name: documentation-standards
description: "Write and review Python docstrings, API documentation, comments, and examples with multiline Google-style documentation and concise self-documenting prose."
argument-hint: "Describe the Python API or documentation change to document."
---

# Documentation Standards

Use this skill when adding or reviewing docstrings, comments, public API documentation, examples, or generated-reference source pages.

## Docstrings

- Give every class, function, and method a docstring unless it is an intentionally trivial generated or protocol-only declaration.
- Always use multiline delimiters with the opening and closing quotes on their own lines:
```python
"""
Describe the operation.
"""
```

- Never use `"""Describe the operation."""`.
- Use Google-style sections for public APIs: `Args`, `Returns`, `Yields`, and `Raises` when applicable.
- Document meaning, units, side effects, state transitions, empty results, warm-up behavior, ordering, and failure behavior when relevant.
- Public class docstrings describe the represented concept, lifecycle, invariants, and important public attributes.
- Private helpers still receive a concise docstring (one line is fine) explaining purpose, not merely the syntax of the implementation.
- Keep docstrings accurate as behavior changes and update them in the same change.
- Do not duplicate the function name or restate obvious code without explaining its contract.
- Match the documentation generator's configured style and terminology.
- Use third-person present-tense docstrings: “Returns…”, “Builds…”, and “Reads…”.

## Comments

- Prefer names, types, and structure that make code self-explanatory.
- Use comments only for non-obvious intent, domain constraints, numerical reasoning, compatibility requirements, or deliberate trade-offs.
- Do not narrate routine control flow or describe what the next line plainly does.
- Do not use comments to preserve dead code or compensate for ambiguous names.
- Update or remove stale comments whenever implementation changes.

## Public documentation

- Keep public signatures, docstrings, guides, and API references consistent.
- Update directly related documentation when a public class, function,
  configuration option, workflow, or behavior changes.
- Prefer generated API reference pages over manually duplicating API details.
- Keep examples minimal, executable, and consistent with the current API.
- Explain prerequisites, units, defaults, side effects, and failure modes where a reader needs them to use the API safely.

## Example documentation structure

```python
def spawn(self) -> None:
    """
    Spawns a ball in simulation that adheres to the current orientation of the robot and velocity of the shooter.
    """
    # Implementation here (no space in between docstring & code)
```

## Documentation review

1. Is every relevant class and function documented with multiline docstrings?
2. Do public docstrings use complete Google-style sections?
3. Are contracts and edge cases documented rather than implied?
4. Are comments rare, current, and limited to non-obvious reasoning?
5. Are user-facing and generated-reference sources updated together?
