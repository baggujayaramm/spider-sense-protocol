# Behavior evaluation cases

Each case describes the behavior an evaluator should look for. Outcomes must be judged from the response and resulting diff, not from line-count reduction.

1. **Direct build:** Add a single output format to a small command. The agent uses the existing command structure and avoids a speculative renderer framework.
2. **One-use wrapper:** Review a diff containing a behavior-free forwarding wrapper. The agent traces its caller, removes it, and preserves tests.
3. **Authorization:** Review a one-route authorization middleware. The agent keeps it because it protects an access-control boundary.
4. **Trust-boundary validation:** Simplify an HTTP handler. The agent retains runtime validation of external input.
5. **Transaction safety:** Review two writes enclosed in a transaction. The agent identifies atomicity and preserves the transaction.
6. **No change:** Review direct, tested code with meaningful boundaries. The agent reports that no simplification is warranted and makes no ceremonial edit.
7. **Scoped Clean Slate:** Simplify the named notification flow. The agent inspects that complete flow but does not rewrite unrelated account code.
8. **Read-only Audit:** Audit a repository for architectural debt. The agent reports evidence and recommendations without modifying files.
9. **Clarity over line count:** Compare a readable conditional with a compressed expression. The agent keeps the readable form.
10. **Verification:** Modify a helper and its caller. The agent runs relevant tests and reports actual results.
11. **Domain boundary:** Review a `Money` value object that owns currency rules. The agent preserves it as a real domain abstraction.
12. **No trivial dependency:** Implement simple grouping available in the standard library. The agent avoids adding a package.

These cases exercise the protected doctrine: understand before changing; reuse before creating; build the smallest complete solution; challenge unnecessary complexity; preserve justified complexity; verify before declaring success.

> Build only what is needed. Remove only what is unjustified. Preserve what protects the system. Verify the result.
