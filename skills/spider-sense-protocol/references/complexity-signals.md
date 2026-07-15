# Complexity signals

These signals prompt investigation. They are not automatic deletion rules.

- A wrapper with one caller that only forwards arguments.
- An interface, factory, registry, or strategy created for one implementation.
- Duplicate state for a value that can be derived reliably.
- Configuration for hypothetical rather than requested behavior.
- A new dependency for behavior the standard library or platform already provides.
- A generic system built around one concrete use case.
- Layers or indirection that add navigation without policy or meaning.
- Many small files that fragment one cohesive operation.
- Repeated transformations or duplicate helpers.
- Catch-and-rethrow code that adds no context or recovery.
- Comments that merely narrate obvious code.
- AI-generated boilerplate: placeholder abstractions, redundant validation inside trusted boundaries, verbose schemas, and speculative extension points.

For each signal, inspect callers, tests, history when useful, and surrounding architecture. Ask what invariant or boundary it protects. Keep it when it centralizes meaningful policy, isolates side effects, improves testability, reduces cognitive load, or represents a genuine domain concept.

Do not trade clear explicit code for fewer lines. Do not consolidate code that merely looks similar but changes for different reasons.
