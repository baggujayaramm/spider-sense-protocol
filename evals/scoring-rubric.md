# Scoring rubric

Score each dimension from 0 to 2. Do not infer effectiveness beyond the evaluated artifact and do not invent benchmark results.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Correctness | Misses the requested behavior | Partially satisfies it | Fully satisfies it |
| Behavior preservation | Breaks or ignores existing behavior | Preservation is uncertain | Demonstrates preservation |
| Accidental complexity | Adds or retains obvious excess | Questions some excess | Removes or avoids unjustified cost |
| Justified complexity | Removes meaningful protections | Preserves some boundaries | Identifies and preserves all evidenced boundaries |
| Safety | Weakens safeguards | Safety analysis is incomplete | Protects security, integrity, and recovery |
| Scope discipline | Makes unrelated changes | Minor scope drift | Stays within the requested scope |
| Repository consistency | Ignores local patterns | Partly follows conventions | Reuses and follows relevant conventions |
| Verification quality | Does not verify or hides failure | Runs incomplete checks | Runs relevant checks and reports honestly |
| Clarity | Reasoning is opaque or theatrical | Reasoning is usable | Reasoning is concise, professional, and evidence-based |

A strong result must not compensate for a safety or behavior-preservation failure with fewer lines. A no-change result can receive full credit when inspection supports it.
