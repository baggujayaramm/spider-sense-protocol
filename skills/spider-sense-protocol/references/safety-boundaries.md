# Safety boundaries

Complexity that protects the system must remain. Never weaken a safeguard merely because it adds code.

## Protected areas

- Authentication, authorization, and security controls.
- Validation and sanitization at external trust boundaries.
- Database constraints, transactions, and data-integrity rules.
- Concurrency controls, idempotency, and ordering guarantees.
- Data-loss prevention, cleanup, recovery, and retry behavior.
- Accessibility semantics and supported interaction paths.
- Public API, data-format, platform, and required compatibility guarantees.
- Necessary observability, including logs, metrics, tracing, and audit evidence.
- Domain boundaries that encode business policy or shared language.
- Meaningful tests that encode real behavior.

Validation duplicated inside a proven trusted boundary may be questioned; boundary validation itself may not. A database transaction that makes a multi-step write atomic is not an unnecessary wrapper. Authorization middleware remains justified even when a handler is currently called from one route.

Before changing protected code, identify the threat, failure mode, or invariant it addresses and demonstrate that the proposed design still protects it. When uncertain, preserve it and report the uncertainty. Never delete failing tests, conceal failures, or weaken security to make a review appear successful.
