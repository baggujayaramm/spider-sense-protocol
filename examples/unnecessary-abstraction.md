# Unnecessary abstraction

## One-use wrapper

An endpoint calls `UserNameService.normalize(value)`, whose only method forwards to `value.strip()`. There is no policy, boundary, or reuse. Calling `strip()` at the endpoint is clearer because readers see the complete behavior without visiting another file.

The decision is based on navigation cost and lack of meaning, not the two lines removed.

## Existing helper

A change introduces a second date parser while the repository already has a tested parser for the same input contract. Reusing the existing helper avoids duplicate edge-case rules and keeps one source of truth. If the contracts differ, keep them separate rather than forcing false reuse.

## Generic factory

A patch adds a provider interface, registry, and factory to construct the application’s single email formatter. No second implementation or runtime selection is required. Constructing the formatter directly is the smallest complete design. Add selection machinery only when a real selection requirement appears.

## Duplicate derived state

A component stores both `items` and `visibleItems`, updating both after every filter change. Because `visibleItems` is a deterministic projection and inexpensive to compute, derive it while rendering. This removes synchronization failure modes. Keep cached derived state when measured performance or an external consistency contract justifies it.

## Readable code over compression

Replacing a clear conditional with a nested one-line expression reduces lines but increases decoding cost. Keep the multi-line conditional. Spider-Sense Protocol optimizes understanding, not character count.
