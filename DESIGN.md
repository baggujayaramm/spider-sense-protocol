# Design

## Problem

AI coding agents can produce a correct local answer while adding architecture the requirement never demanded: speculative interfaces, generic factories, duplicate state, extra dependencies, or configuration for imagined futures. A deletion-only response is equally dangerous because some complexity protects real system properties.

Spider-Sense Protocol targets the lowest justified complexity, not the smallest textual artifact. Its distinctive design is:

> Prevention before implementation plus skeptical review after implementation, governed by preservation of justified complexity.

## Canonical doctrine

1. Understand before changing.
2. Reuse before creating.
3. Build the smallest complete solution.
4. Challenge unnecessary complexity.
5. Preserve justified complexity.
6. Verify before declaring success.

> Build only what is needed. Remove only what is unjustified. Preserve what protects the system. Verify the result.

These principles are protected. They must not be reinterpreted as line-count, file-count, function-count, abstraction-count, or dependency-count targets.

## Two passes, one standard

Prevention begins with the actual requirement and repository context. The agent reads guidance, conventions, relevant tests, and surrounding code; searches for reusable behavior; and prefers established, standard, native, or already-installed capabilities. It builds only the missing behavior.

Skeptical review begins from the Git diff when available. The agent inspects each new layer, helper, state value, dependency, and option, then traces callers and invariants before changing it. This catches accidental complexity after concrete code makes its cost visible.

Both passes use the same standard: does this structure earn its cognitive and operational cost by solving a real problem or protecting something real?

## Simple is not short

Readable multi-line code may be simpler than a compressed expression. Small local repetition may be clearer than a generic system. A named domain type may be simpler for users of a business rule than raw primitives. The objective includes understandability, debuggability, resistance to misuse, repository consistency, and complete behavior.

## Preservation and no-change outcomes

Authentication, authorization, trust-boundary validation, transactions, concurrency, integrity, recovery, accessibility, observability, compatibility, and meaningful domain boundaries justify complexity when they protect real behavior. Tests encoding that behavior are evidence, not obstacles.

The protocol therefore permits and values the conclusion “No simplification is warranted.” A review that confirms a design is appropriately simple is useful without generating a diff.

## Architecture

The first implementation is instruction-first. One canonical `SKILL.md` provides concise procedure and links directly to focused references. Examples demonstrate judgment. Evaluation cases describe expected behavior. A standard-library validator and tests detect missing package elements and weakening of protected doctrine.

Future host support should use thin adapters: translate host-specific discovery or metadata into the canonical skill without copying its doctrine. This keeps one source of truth and prevents compatibility work from turning into parallel implementations.

## Non-goals

The project is not a line-count optimizer, automatic deletion tool, repository rewriter, background service, telemetry system, lifecycle-hook manager, hidden prompt injector, universal agent integration, plugin framework, or model benchmark. It does not weaken safeguards for visual simplicity or promise compatibility it has not tested.
