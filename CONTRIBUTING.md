# Contributing

Thank you for helping improve Spider-Sense Protocol.

Before opening a change, read `AGENTS.md`, the relevant skill references, and existing evaluations. Keep proposals tied to an observed need. Changes should preserve the six canonical principles, safety boundaries, original language, and the distinction between simple and short.

## Development

Use Python 3; no third-party packages are required.

```bash
make check
make package
```

Add or update deterministic tests for intentional doctrine or validator changes. Add behavior evaluation cases without claiming results that have not been reproduced. Do not remove safeguards or tests merely to simplify an implementation.

Pull requests should explain the problem, the smallest complete solution, protected behavior, and commands actually run. Include related issues when available. Keep unrelated changes separate and inspect the final diff before submitting.
