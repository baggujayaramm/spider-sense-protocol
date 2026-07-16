# Spider-Sense Protocol

> Detect excess. Protect intent.

AI coding agents rarely struggle to produce code. They struggle to know when enough code already exists.

Give an agent one concrete requirement and it may return wrappers that only forward arguments, interfaces with one implementation, service layers with no policy, generic systems for one use case, duplicate state, dependencies for trivial behavior, and configuration for futures nobody requested.

Spider-Sense Protocol is an engineering-judgment skill for AI coding agents. It operates before implementation to prevent unnecessary machinery and after implementation to inspect generated code with informed skepticism. Its target is simple:

> The lowest justified complexity that fully satisfies the task.

```text
Feature request:
Save a user preference.

Agent output:
component
→ hook
→ service
→ repository
→ adapter
→ storage wrapper
→ localStorage.setItem()

Spider-Sense question:
What value do the six intermediate layers provide?
```

If those layers enforce policy, isolate an external integration, protect a trust boundary, provide meaningful reuse, or create a valuable test seam, they stay. The skill challenges complexity; it does not blindly delete it.

This is not a shortest-code tool. It does not reward fewer lines, files, functions, or abstractions at any cost. It rewards code that is complete, clear, safe, justified, and easy to maintain.

## The doctrine

1. Understand before changing.
2. Reuse before creating.
3. Build the smallest complete solution.
4. Challenge unnecessary complexity.
5. Preserve justified complexity.
6. Verify before declaring success.

> Build only what is needed. Remove only what is unjustified. Preserve what protects the system. Verify the result.

## Two passes, one standard

Spider-Sense applies the same question on both sides of implementation: does this structure solve a real problem or protect something real?

### Before code exists

- Understand the observable requirement.
- Inspect repository guidance, conventions, tests, and surrounding code.
- Reuse behavior the repository already has.
- Prefer native platform features and the standard library.
- Prefer a suitable installed dependency over a duplicate implementation.
- Add only the behavior that is missing.

### After code exists

- Inspect the Git diff.
- Trace callers and protected invariants.
- Challenge new abstractions, state, dependencies, and configuration.
- Remove accidental complexity without erasing behavior.
- Preserve boundaries that protect the system.
- Run relevant verification.
- Accept **no change required** when the implementation is already justified.

```text
Understand
   ↓
Inspect
   ↓
Reuse
   ↓
Implement
   ↓
Review
   ↓
Preserve or simplify
   ↓
Verify
```

## Not another clean-code manifesto

> Complexity is allowed. Unjustified complexity is not.

Simple does not mean short. Repetition is not automatically bad. An interface with one implementation may still express a real domain boundary. Validation may correctly exist at multiple trust boundaries. Architecture may protect business rules, integrations, security, or consistency. Sometimes the best review produces no diff at all.

The original spark paired the discipline of reusing what already works with a Gilfoyle-like suspicion of wrappers, speculative abstractions, needless service layers, and architectural theater. Spider-Sense Protocol turns that instinct into an original, evidence-based engineering practice: investigate before judging, preserve what earns its cost, and do not manufacture work for the sake of visible activity.

## Modes and usage

### Build

Prevent unnecessary complexity while implementing a feature or fix.

```text
Use $spider-sense-protocol in Build mode to add CSV export. Reuse the existing report flow and implement only what is missing.
```

### Review

Inspect completed code or a Git diff and simplify conservatively.

```text
Use $spider-sense-protocol in Review mode on the current Git diff. Simplify accidental complexity and preserve justified boundaries.
```

For analysis without edits:

```text
Use $spider-sense-protocol in Review mode on the current Git diff. Read only: report findings and do not modify files.
```

### Clean Slate

Perform a deeper simplification pass over one explicitly bounded subsystem. This is not permission to rebuild the repository.

```text
Use $spider-sense-protocol in Clean Slate mode on the notification delivery flow only. Preserve public behavior and security boundaries.
```

### Audit

Analyze repository-wide accidental complexity. Audit is read-only by default.

```text
Use $spider-sense-protocol in Audit mode. Identify architectural sediment and recommend bounded improvements without editing files.
```

## Safety

Spider-Sense must not simplify away:

- authentication or authorization,
- validation at trust boundaries,
- database constraints or transactions,
- concurrency and data-integrity protections,
- required recovery and cleanup,
- accessibility,
- necessary observability,
- public contracts and required compatibility,
- meaningful domain boundaries,
- tests that encode real behavior.

> When uncertain, preserve the complexity and report why.

## Early field result: Yorai

The first real-world evaluation began as a read-only review of Yorai. Spider-Sense distinguished unreachable browser-local writers from legacy readers that still preserved historical browser-created content, then recommended a bounded, low-risk cleanup instead of a broad rewrite.

The implementation removed 442 lines of unreachable client code, including unused local mutation paths and fallback components. It kept the historical `localStorage` readers. It also preserved authentication, authorization, moderation, notifications, idempotency, freshness, filtering, API contracts, Prisma, migrations, styling, and domain rules.

Verification passed lint, TypeScript type-checking, 73 tests, Prisma validation, a production build, and Git diff checks.

This is an early field result, not a scientific benchmark and not evidence of universal effectiveness. The useful result was not that it deleted 442 lines. The useful result was that it knew which 442 lines were dead and which legacy complexity still protected user data.

## Installation

Spider-Sense Protocol is a portable, instruction-first Agent Skill. Clone this repository, then install the canonical skill directory using the location supported by your client.

### Codex: user-level

For local development, symlink the skill so repository updates are picked up in place:

```bash
mkdir -p "$HOME/.agents/skills"
ln -s "$(pwd)/skills/spider-sense-protocol" "$HOME/.agents/skills/spider-sense-protocol"
```

To install a copy instead:

```bash
mkdir -p "$HOME/.agents/skills"
cp -R skills/spider-sense-protocol "$HOME/.agents/skills/"
```

### Codex: repository-level

From the target repository, copy the skill into its repository-scoped skills directory:

```bash
mkdir -p .agents/skills
cp -R /path/to/spider-sense-protocol/skills/spider-sense-protocol .agents/skills/
```

Codex detects skill changes automatically; restart Codex if the skill does not appear.

### Other compatible clients

Copy `skills/spider-sense-protocol` into the skill directory documented by an Agent Skills-compatible client. Discovery and installation vary by host; support is not claimed for every CLI or AI agent.

## Project status

Spider-Sense Protocol is in its first practical stage. The canonical skill, safety doctrine, evaluation cases, validation, tests, and packaging are present. Broader agent-specific adapters and comparative model evaluations remain future work.

## Repository structure

- [`skills/spider-sense-protocol/`](skills/spider-sense-protocol/) contains the canonical `SKILL.md`, host metadata, and focused references.
- [`examples/`](examples/) demonstrates unnecessary abstractions, justified complexity, no-change outcomes, and review reporting.
- [`evals/`](evals/) contains behavior cases, trigger cases, and the scoring rubric.
- [`scripts/validate_skill.py`](scripts/validate_skill.py) validates package structure and protected doctrine.
- [`tests/test_repository.py`](tests/test_repository.py) protects repository contents, principles, safety boundaries, and evaluation data.
- [`DESIGN.md`](DESIGN.md) explains the rationale, architecture, and non-goals.

## Validation

The validator and tests use Python 3 and require no third-party packages. `make` provides convenience targets.

```bash
python3 scripts/validate_skill.py
make validate
make check
make package
```

`make package` validates and tests the project before rebuilding `dist/spider-sense-protocol.zip`.

## Tests

Run the standard-library unit test suite directly or through `make`:

```bash
python3 -m unittest discover -s tests -v
make test
```

## Evaluation

The cases in [`evals/`](evals/) assess correctness, behavior preservation, accidental and justified complexity, safety, scope discipline, repository consistency, verification, and clarity. They are foundations for reproducible assessment, not model-performance claims. Results are judged from behavior and diffs, never line count alone.

## Contributing

Contributions are welcome. Read [`CONTRIBUTING.md`](CONTRIBUTING.md), follow [`AGENTS.md`](AGENTS.md), and keep proposals tied to an observed need. Report security issues through [`SECURITY.md`](SECURITY.md).

## License

Spider-Sense Protocol is available under the [MIT License](LICENSE).

This is an independent, unofficial open-source project. It is not affiliated with, endorsed by, or sponsored by Marvel, Sony, Disney, or related rights holders. The project does not use Marvel logos, Spider-Man artwork, character likenesses, copied dialogue, or copyrighted visual assets.
