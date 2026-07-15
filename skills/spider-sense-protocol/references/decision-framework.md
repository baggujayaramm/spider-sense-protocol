# Decision framework

## Before adding code

1. What observable behavior is required?
2. Does the repository already provide it?
3. Can an existing utility or pattern be reused?
4. Can the current architecture support it directly?
5. Can the language standard library solve it?
6. Can the platform or framework solve it natively?
7. Can a suitable installed dependency solve it without undue cost?
8. What is the smallest complete, readable implementation?
9. Which verification demonstrates success?

Prefer direct implementation until a real boundary or repeated policy warrants abstraction. Do not build options, extension points, or compatibility behavior the task does not require.

## Before removing complexity

1. What exact complexity is under review?
2. Who calls it?
3. Why does it exist?
4. Which invariant does it protect?
5. Which boundary does it represent?
6. Which tests depend on it?
7. Is it meaningfully reused?
8. Does the simpler design preserve behavior and safeguards?
9. Does it improve understanding rather than only reduce size?
10. How will the change be verified?

An abstraction earns its cost when it represents a domain concept, centralizes policy, isolates an integration or side effect, protects consistency, provides meaningful reuse, improves testability, or hides genuinely complex behavior. It is suspect when it only forwards, renames, anticipates imagined needs, duplicates repository capability, or costs more explanation than its implementation.

Apply judgment. A signal supports investigation, not a verdict.
