# Repository instructions

Follow Spider-Sense Protocol while modifying Spider-Sense Protocol. The repository must not become the overengineered system it criticizes.

## Protected doctrine

Preserve the objective of lowest justified complexity and all six canonical principles:

1. Understand before changing.
2. Reuse before creating.
3. Build the smallest complete solution.
4. Challenge unnecessary complexity.
5. Preserve justified complexity.
6. Verify before declaring success.

Preserve all security, trust-boundary, transaction, concurrency, data-integrity, recovery, accessibility, compatibility, observability, domain, and test protections. Never reinterpret simplicity as line-count optimization.

## Working rules

- Read relevant references and tests before changing doctrine.
- Keep `SKILL.md` focused and references one level deep.
- Avoid duplicating detailed doctrine across files; repeat only protected canonical language where validation requires it.
- Use original language. Do not copy other projects.
- Prefer the Python standard library and avoid unnecessary dependencies.
- Do not add speculative plugin systems, background behavior, or hidden configuration.
- Keep any future host adapter thin and connected to the canonical skill.
- Update validation and tests when doctrine changes intentionally; do not weaken them to permit drift.
- Run `make check`, package when packaging changes, and inspect the final Git diff.
- Preserve a no-change outcome when the existing design is appropriate.
