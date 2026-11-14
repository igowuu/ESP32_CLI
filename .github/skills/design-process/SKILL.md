---
argument-hint: Describe the Python system, component, or change whose
  design should follow these standards.
description: Apply the project's Python design principles, architecture
  patterns, object-modeling practices, API boundaries, state-management
  rules, and separation-of-concerns standards when designing, creating,
  reviewing, or refactoring Python systems.
name: design-process
---

# Python Design Standards

Use this skill whenever designing, creating, reviewing, or refactoring
Python architecture, classes, interfaces, domain models, or application
logic. Treat these rules as the default design standard unless an
explicit requirement makes a different choice necessary. When extending
an existing project, preserve its established architecture and
conventions unless the requested change requires otherwise.

## Core design principles

-   Prefer correctness, clarity, and explicit semantics over cleverness
    or brevity.
-   Make code self-documenting through precise domain names, narrow
    responsibilities, useful types, and simple control flow.
-   Keep changes cohesive and localized. Do not mix unrelated cleanup
    with a feature or bug fix.
-   Preserve existing behavior unless the requested change explicitly
    requires a behavior change.
-   Surface invalid states and operational failures explicitly. Do not
    hide failures behind broad exception handlers, silent defaults, or
    success-shaped fallbacks.
-   Reuse existing abstractions and helpers before introducing another
    implementation of the same concept.
-   Do not abstract something merely because abstraction is possible.
    Abstract only when it serves a real design requirement or enables a
    meaningful variation, contract, or boundary.
-   Prefer the smallest design that clearly expresses the domain and
    satisfies the requirements.

## System and repository architecture

-   Organize code by domain and responsibility rather than by technical
    convenience.
-   Keep related interfaces, implementations, state objects, and value
    objects together in focused subpackages.
-   Keep modules small enough that their public purpose is apparent from
    the module name. Split a module when unrelated responsibilities
    begin to accumulate.
-   Define package boundaries deliberately. Use `__init__.py` when
    creating a package, and do not use wildcard imports.
-   Keep public API modules stable and avoid exposing internal
    implementation details accidentally.
-   Put reusable domain logic in the library or domain layer; put
    orchestration in runners, application services, or equivalent
    coordinating components.
-   Keep application orchestration separate from reusable domain
    calculations and policies.
-   Preserve established project structure when extending an existing
    codebase; do not reorganize unrelated modules as part of a localized
    change.

## Domain modeling and naming

-   Names must communicate the domain concept, unit, lifecycle, and role
    of a value.
-   Use nouns for values, records, policies, contexts, configurations,
    and services.
-   Use verbs for operations and queries, such as `calculate_`,
    `build_`, `create_`, `update_`, `apply_`, `validate_`, or
    `publish_`.
-   Use `is_`, `has_`, `can_`, or `should_` prefixes for booleans. Do
    not encode booleans as ambiguous integers or strings.
-   Use singular names for one object and plural names for collections.
    Name a collection by what it contains, not by its storage mechanism.
-   Never use meaningless names such as `a`, `b`, `c`, `x`, or `tmp`
    when a meaningful name is available, including inside mathematical
    expressions.
-   Include units and semantic meaning in names when a primitive type is
    insufficient.
-   Use domain type aliases for recurring unit concepts when they
    improve readability. Keep aliases descriptive and consistent within
    the codebase.
-   In equations, name intermediate values after their meaning (for
    example, `mean`, `variance`, `standard_deviation`, `resistance`, or
    `force`) rather than using unexplained single-letter variables.
-   Use parameter names that describe behavior and domain meaning, not
    merely the parameter's type.
-   Preserve public parameter names once published. Rename them only
    through a deliberate compatibility change rather than silently
    breaking callers.

## Type-driven design and contracts

-   Annotate every public function, method, constructor, and
    module-level public value. Annotate private functions and meaningful
    local values as well.
-   Always annotate return types, including `-> None`.
-   Prefer precise types over `Any`. If `Any` is unavoidable at an
    integration boundary, isolate it at that boundary.
-   Use `None` for an intentionally absent value and annotate it
    explicitly. Do not use sentinel strings, magic numbers, or empty
    containers to represent absence.
-   Model immutable event snapshots and value records with `NamedTuple`,
    frozen dataclasses, or another established immutable representation
    when mutation is not part of the domain.
-   Use dataclasses for configuration objects or records whose fields
    define their identity.
-   Use abstract base classes and protocols to define contracts. Keep
    those contracts small and implementations substitutable and focused.
-   Use `TypeVar`, `Generic`, and bounded generics when they preserve a
    meaningful relationship between related input and output types. Do
    not add generics only for appearance.
-   Use aliases for domain units or recurring compound types, not to
    obscure a simple type.
-   Prefer properties for read-only access to maintained state.
-   Do not expose mutable internal collections directly.
-   Avoid unnecessary casts or type suppression. Fix the type or add a
    guard instead of using `cast`, `Any`, or `as` to conceal a real
    mismatch. Use them only when an unavoidable, loosely typed
    integration boundary justifies them.

## Classes, objects, and composition

-   Give every class one clear responsibility and a descriptive class
    docstring.
-   Keep constructor parameters explicit and meaningful. Do not accept
    an unstructured dictionary when a typed configuration object is
    appropriate.
-   Store implementation state in private attributes and expose only the
    operations needed by callers.
-   Validate invariants at the boundary where invalid state would
    otherwise enter. Raise a specific, meaningful exception and include
    enough context to diagnose it.
-   Use abstract methods for required subclass behavior and keep the
    abstract contract small.
-   Use composition for policies, rules, handlers, and calculators that
    can vary independently.
-   Avoid deep inheritance when a collaborator or composed policy is
    sufficient.
-   Keep implementations focused and substitutable for their declared
    contracts.
-   Implement `__repr__` when a concise representation substantially
    improves debugging or logging. Make it deterministic and include
    important configuration; this is most useful at public API
    boundaries.
-   Keep event and value objects immutable when they represent
    historical facts.
-   When a class maintains rolling or incremental state, make
    initialization, update order, warm-up behavior, and current-value
    semantics explicit.
-   Expose behavior through deliberate public methods and properties
    rather than leaking internal representation.

## Functions, responsibilities, and control flow

-   Keep each function focused on one operation.
-   Extract a helper when a calculation, validation, or transformation
    has a distinct semantic purpose that deserves a name.
-   Prefer guard clauses and straightforward branches over deeply nested
    conditionals.
-   Make side effects visible in names and docstrings. A function that
    mutates state, publishes an event, writes storage, or performs I/O
    must make that behavior clear.
-   Keep pure calculations separate from orchestration and side effects
    where practical.
-   Return stable, documented shapes. Use a typed record or named tuple
    when multiple return values have meaning; do not return an
    unexplained positional tuple.
-   Preserve ordering when ordering is semantically meaningful, and
    encode the ordering rule in the implementation and tests.
-   Use comprehensions for simple transformations and filters. Use a
    normal loop when the logic has multiple steps, side effects, or
    important intermediate values.
-   Do not silently discard failed provider, storage, parsing, or
    calculation work. Catch only specific exceptions that can be handled
    meaningfully; log when useful, then re-raise or return an explicitly
    documented absence as appropriate.
-   Avoid hidden global state and implicit mutation. Pass dependencies
    explicitly.

## State, configuration, and units

-   Centralize configuration in typed configuration objects rather than
    scattering literals through business logic.
-   Name constants by the invariant they represent, not by where they
    happen to be used.
-   Avoid magic numbers. Give thresholds, multipliers, priorities, and
    time intervals descriptive names or configuration fields.
-   Preserve units at system boundaries. Convert timestamps, prices,
    percentages, quantities, and intervals once, then use a consistent
    internal representation.
-   Document inclusive and exclusive boundaries, timezone assumptions,
    precision, and rounding behavior whenever they affect results.
-   Make lifecycle and state-transition semantics explicit, especially
    for incremental, rolling, or time-dependent components.
-   Define initialization, update ordering, warm-up behavior, and the
    meaning of the current value for stateful components.

## Documentation as part of the design

-   Every class and every function or method should generally have a
    docstring.
-   Use multiline docstrings with opening and closing delimiters on
    their own lines; do not use one-line delimiter forms.
-   Public APIs must use the project's configured docstring convention
    (Google style in the source standard). Include `Args`, `Returns`,
    `Yields`, and `Raises` sections when applicable.
-   Describe parameters and return values in terms of domain meaning,
    units, state changes, and failure behavior.
-   Class docstrings should state what the object represents and, when
    useful, its lifecycle or invariants. Document public attributes for
    record-like classes.
-   Document why nonobvious or design-specific choices are made when the
    reason would not be clear from the implementation.
-   Method docstrings should state what is updated, returned, published,
    persisted, or validated. Mention warm-up or empty-result behavior
    explicitly.
-   Do not duplicate a function name or restate obvious syntax without
    explaining the contract.
-   Keep docstrings accurate as behavior changes. Update documentation
    in the same change as the implementation.
-   Prefer expressive names and structure over comments. Reserve
    comments for non-obvious intent, domain constraints, numerical
    reasoning, compatibility requirements, or deliberate trade-offs.
-   Do not comment what the next line plainly does, narrate routine
    control flow, preserve dead code, or compensate for ambiguous names.
    Update or remove comments that no longer describe the
    implementation.

## Public API and compatibility

-   Keep public APIs discoverable through typed signatures and accurate
    docstrings.
-   Keep public API modules stable and avoid exposing internal
    implementation details accidentally.
-   Preserve published public parameter names and behavior unless a
    deliberate compatibility change is required.
-   When adding or changing public classes, functions, configuration, or
    workflows, update user-facing documentation and API reference
    sources.
-   Follow the project's existing documentation navigation and
    generated-reference conventions. Do not hand-maintain generated API
    pages unless the documentation workflow requires it.
-   Keep examples minimal, executable, and consistent with the current
    public API.

## Change discipline

-   Make the smallest cohesive change that satisfies the requirement.
-   Preserve existing behavior unless behavior change is explicitly part
    of the task.
-   Reuse established project abstractions before creating new ones.
-   Keep unrelated cleanup, formatting changes, and architectural
    redesign out of focused feature or bug-fix work.
-   When a design decision depends on an unstated requirement, identify
    the uncertainty rather than silently inventing a requirement.
