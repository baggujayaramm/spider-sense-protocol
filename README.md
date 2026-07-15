# Spider-Sense Protocol

> Detect excess. Protect intent.

Spider-Sense Protocol is a portable, instruction-first Agent Skill with validation and evaluation foundations. It guides AI coding agents toward the lowest justified complexity that fully satisfies a task—first by preventing unnecessary machinery, then by skeptically reviewing what was built.

AI-assisted changes can acquire wrappers, layers, dependencies, and options faster than their purpose can be explained. Code-shortening is not the answer: short code can be obscure, and real systems need security, data integrity, recovery, accessibility, and domain boundaries. Spider-Sense Protocol asks every abstraction to justify its cost without prejudging the answer.

The distinctive design is prevention before implementation plus a Gilfoyle-inspired skeptical review after implementation, governed by preservation of justified complexity. The inspiration is an exacting engineering attitude, not character imitation: reviews remain professional, evidence-based, and respectful. This is an original implementation; it does not copy another project’s text, code, structure, or branding.

## Core principles

1. Understand before changing.
2. Reuse before creating.
3. Build the smallest complete solution.
4. Challenge unnecessary complexity.
5. Preserve justified complexity.
6. Verify before declaring success.

> Build only what is needed. Remove only what is unjustified. Preserve what protects the system. Verify the result.

Simple does not mean fewest lines or files. It means necessary, understandable, appropriately structured, easy to debug, difficult to misuse, and consistent with the repository.

## Workflow and modes

The skill reads repository guidance, relevant code and tests, reusable behavior, and the current diff where applicable. It prefers existing patterns, standard-library tools, native platform capabilities, and suitable installed dependencies. After a change, it reviews the result and verifies it.

- **Build** prevents accidental complexity while implementing a feature or fix.
- **Review** conservatively challenges a completed change; no change is a valid outcome.
- **Clean Slate** deeply simplifies one explicitly named area without becoming a repository rewrite.
- **Audit** examines repository-wide architectural debt and is read-only by default.

See [DESIGN.md](DESIGN.md) for the rationale and the skill’s [focused references](skills/spider-sense-protocol/references) for operational detail.

## Installation and use

Install by copying `skills/spider-sense-protocol` into the skills directory supported by your agent. For Codex, copy it into `${CODEX_HOME:-$HOME/.codex}/skills/` and restart or refresh skill discovery as required by your Codex environment.

Invoke it explicitly in Codex with a request such as:

```text
Use $spider-sense-protocol to implement this feature without unnecessary abstractions.
```

Or use it with another Agent Skill-compatible host that accepts the same `SKILL.md` format. Installation and automatic discovery differ by host; compatibility is not universal or guaranteed.

Examples in [`examples/`](examples) cover unnecessary abstractions, protected complexity, no-change reviews, and a sample final report.

## Safety

The protocol never treats safeguards as waste. Authentication, authorization, external validation, transactions, concurrency controls, data integrity, cleanup, recovery, accessibility, observability, compatibility, domain boundaries, and meaningful tests remain unless an equally safe and verified design replaces them. When purpose is uncertain, preserve the complexity and report the uncertainty.

## Validation and testing

The project is offline and dependency-free at runtime. It requires Python 3 and `make` for the convenience commands.

```bash
make validate
make test
make check
make package
```

The validator checks package structure and doctrine. Standard-library unit tests protect the canonical principles, safety boundaries, evaluation data, and validator behavior. Evaluation cases are foundations for reproducible assessment; this project makes no model-performance claims.

## Status and roadmap

This first release provides the canonical skill, focused references, judgment-based examples, evaluation cases, offline validation, tests, and packaging. Future work may add evidence-backed evaluations and thin host adapters that reference the same doctrine without duplicating it. It will not grow automatic hooks, hidden prompt injection, telemetry, or broad integrations without a demonstrated need and explicit design review.

Contributions are welcome; read [CONTRIBUTING.md](CONTRIBUTING.md) and preserve the protected doctrine. Security reports should follow [SECURITY.md](SECURITY.md). Licensed under the [MIT License](LICENSE).

Spider-Sense Protocol is an independent, unofficial open-source project and is not affiliated with, endorsed by, or sponsored by Marvel, Sony, Disney, or related rights holders. Similar broad engineering principles exist in YAGNI, KISS, and refactoring practice; this project’s implementation and expression are independent.
