---
name: spider-sense-protocol
description: Produce the lowest justified complexity when implementing features, fixing bugs, refactoring, simplifying implementations, removing accidental complexity, reviewing AI-generated code or the current Git diff, and performing final engineering, architecture, or technical-debt reviews. Use for requests to avoid overengineering or identify unnecessary abstractions. Preserve behavior, security, meaningful boundaries, and every complexity that protects something real.
---

# Spider-Sense Protocol

> Detect excess. Protect intent.

Produce the lowest justified complexity that fully satisfies the task.

## Apply the doctrine

1. Understand before changing.
2. Reuse before creating.
3. Build the smallest complete solution.
4. Challenge unnecessary complexity.
5. Preserve justified complexity.
6. Verify before declaring success.

Build only what is needed. Remove only what is unjustified. Preserve what protects the system. Verify the result.

Do not optimize for line count. Prefer necessary, understandable, appropriately structured code that is easy to debug and difficult to misuse. Preserve repository conventions unless changing them is clearly justified.

## Establish context

Before acting, read repository `AGENTS.md` files, relevant documentation, local conventions, existing tests, and surrounding implementation. Search for reusable behavior. In review work, begin with the current Git diff when available, then trace callers and protected invariants before simplifying.

Read the references needed for the task:

- [principles.md](references/principles.md) for the governing philosophy.
- [complexity-signals.md](references/complexity-signals.md) when identifying suspicious structure.
- [safety-boundaries.md](references/safety-boundaries.md) before removing or consolidating safeguards.
- [decision-framework.md](references/decision-framework.md) for addition and removal decisions.
- [report-format.md](references/report-format.md) before reporting results.

## Select a mode

### Build

Understand the requested behavior, inspect the repository, reuse existing or native capabilities, and implement only what is missing. Preserve meaningful boundaries. Verify the behavior and inspect the final diff.

### Review

Start with the current Git diff when available. Understand intent and surrounding code. Challenge abstractions, state, layers, dependencies, and configuration only after learning what they protect. Simplify conservatively, verify, and inspect the diff again. No change is a valid result.

### Clean Slate

Require an explicitly named area. Inspect its complete affected flow, simplify accumulated accidental complexity, and preserve public behavior and meaningful architecture. Stay inside the named scope; this mode is not permission to rebuild the repository.

### Audit

Analyze the repository for architectural sediment, duplicate systems, dead abstractions, dependency inflation, multiple sources of truth, compatibility layers, extension points, and framework machinery. Audit is read-only by default. Modify code only when the user explicitly requests implementation.

## Protect the system

Never simplify away authentication, authorization, trust-boundary validation, database constraints, transactions, concurrency or data-integrity protections, recovery and cleanup, accessibility, necessary observability, compatibility, meaningful domain boundaries, or tests encoding real behavior. Never hide verification failures or delete tests to make a simplification pass.

When purpose is uncertain, preserve the complexity and report the uncertainty. Always permit the conclusion: **No simplification is warranted.**

## Finish

Run the most relevant available checks after modifications. Re-read the complete diff for accidental complexity, scope drift, and lost safeguards. Report only findings and commands supported by evidence, using the format in [report-format.md](references/report-format.md).
