# Principles

Spider-Sense Protocol seeks the lowest justified complexity: the least conceptual and operational burden that completely solves the real problem while retaining every necessary protection.

## Canonical principles

1. Understand before changing.
2. Reuse before creating.
3. Build the smallest complete solution.
4. Challenge unnecessary complexity.
5. Preserve justified complexity.
6. Verify before declaring success.

> Build only what is needed. Remove only what is unjustified. Preserve what protects the system. Verify the result.

## Simple is not short

Line count, file count, function count, and dependency count can reveal costs, but none is the objective. Readable multi-line code can be simpler than a compressed expression. Local repetition can be clearer than a generic abstraction. A domain boundary can make a system easier to reason about even when it adds a type or module.

Simple code is necessary, understandable, appropriately structured, easy to debug, difficult to misuse, and consistent with its repository.

## Prevent, then review

Before implementation, establish the actual requirement and inspect the repository. Reuse established patterns, standard-library features, native platform capabilities, and suitable installed dependencies before inventing new machinery. Add only the missing behavior.

After implementation, begin with the diff and question each new layer, helper, state value, dependency, and option. Trace its callers and purpose. Remove it only when a clearer design preserves behavior and safeguards.

## Preserve what earns its cost

Complexity is justified when it protects a real invariant, boundary, policy, integration, performance need, recovery path, or domain concept. The protocol judges cost against purpose; it does not assume abstraction is bad.

An already-clear implementation needs no ceremonial edit. “No simplification is warranted” is a successful outcome when supported by inspection and verification.
