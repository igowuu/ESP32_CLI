---
name: coding-standards
description: "Formatting, naming, import, typing, and stylistic conventions when creating, reviewing, or refactoring code."
argument-hint: "Describe the Python code or change to which these style standards should be applied."
---

# Coding Standards

Use this skill for Python style and language-level conventions. Use the other focused skills for documentation, design, implementation, debugging, and tests.

## Formatting and layout

- Follow PEP 8 and the repository's configured formatter and linter (if applicable).
- Keep lines readable and consistently formatted. Prefer the formatter over manual alignment.
- Use four spaces for indentation. Never use tabs.
- Separate top-level classes and functions with two blank lines. Separate methods within a class with one blank line.
- Keep one statement per line and avoid semicolons.
- Use trailing commas in multiline collections, calls, and definitions.
- Prefer parentheses for multiline expressions rather than backslashes.
- Use blank lines to separate logical sections, not to create visual noise.
- Keep modules focused and avoid module-level executable work unless it is a deliberate entry point.

## Imports

- Order imports in groups: future, standard library, third party, then local package imports.
- Separate import groups with one blank line.
- Prefer explicit imports and import names from their defining module.
- Do not use wildcard imports.
- Keep imports sorted consistently and remove unused imports.
- Define module-level aliases, constants, and type variables after imports and before classes and functions.
- Use a module-level logger as `logger = logging.getLogger(__name__)` when logging is required.

## Naming

Names must communicate the meaning, unit, role, and lifecycle of a value. Never use meaningless names such as `a`, `b`, `c`, `x`, or `tmp` when a meaningful name is available, including inside mathematical expressions.

- Use `snake_case` for modules, packages, functions, methods, parameters, local variables, and instance attributes.
- Use `PascalCase` for classes, protocols, enums, exceptions, and named records.
- Use `UPPER_SNAKE_CASE` for constants.
- Prefix implementation details with one underscore.
- Use verbs for actions and queries: `get_`, `calculate_`, `build_`, `create_`, `update_`, `apply_`, `validate_`, and `publish_` are useful patterns.
- Use nouns for values, records, policies, contexts, configurations, and services.
- Use `is_`, `has_`, `can_`, and `should_` for booleans.
- Use singular names for one object and plural names for collections.
- Name callback parameters by role, such as `event`, `handler`, `factory`, or `subscriber`.
- Name exception variables only when they are used.
- Include units and semantic meaning in names when a primitive type is otherwise ambiguous, such as `timestamp_ms`, `position_units`, or `drawdown_percent`, unless if an explicit standard is used throughout the codebase.
- Name mathematical intermediates by meaning, such as `mean`, `variance`, `standard_deviation`, `band_width`, or `oldest_value`.
- Use descriptive type-variable names such as `ResultT`, `ConfigT`, or `ContextT`.
- Preserve public parameter names once published unless a compatibility change is intentional.

## Types and annotations

- Annotate every public and private function, method, and constructor, including `-> None`.
- Annotate meaningful local variables and public module-level values.
- Prefer modern union syntax (`A | None`) and built-in collection generics (`list[str]`, `tuple[int, ...]`, and `dict[str, Value]`).
- Prefer precise types over `Any`. Isolate and explain unavoidable untyped integration boundaries.
- Use `None` for absence and annotate it explicitly. Do not use sentinel strings, magic numbers, or empty containers to represent absence.
- Use `TypeVar`, `Generic`, and bounds when they preserve a real relationship between types.
- Avoid unnecessary casts. Fix the type or add a runtime guard instead of using `cast`, `Any`, or an equivalent suppression.

## Python idioms

- Prefer straightforward expressions, guard clauses, and shallow nesting.
- Use comprehensions for simple transformations and filters; use loops when the operation has multiple steps or meaningful intermediate values.
- Prefer properties for read-only access to maintained state.
- Use dataclasses or named records when fields have semantic names.
- Use `Enum` for a closed set of named values rather than unexplained strings.
- Use context managers for resources that must be closed or released.
- Prefer immutable values when mutation is not part of the model.
- Avoid hidden global state and unnecessary mutation.
- Do not use mutable default arguments.
- Compare against `None` with `is None` and `is not None`.
- Use `logging` rather than `print` for application diagnostics.
- Raise specific exception types with useful messages.
- Keep `__repr__` deterministic, concise, and useful when a public object benefits from a debugging representation.

## Style review checklist

1. Are imports grouped, explicit, sorted, and free of unused names?
2. Do names describe semantic meaning and units rather than implementation details?
3. Are functions, methods, constructors, and meaningful values fully typed?
4. Is the code formatted consistently with the configured tooling?
5. Are control flow and expressions idiomatic without obscuring intent?
6. Are mutable defaults, unexplained literals, wildcard imports, and unnecessary casts absent?
