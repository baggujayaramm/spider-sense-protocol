# Justified complexity

## Authorization middleware

Only one route currently uses a middleware that verifies tenant membership. The middleware still protects an authorization boundary and centralizes security policy. One caller does not make it disposable.

## External validation

An API parses and validates every incoming webhook before dispatch. Even when the downstream service has types, network input is untrusted. Preserve boundary validation; static types do not authenticate runtime data.

## Database transaction

Creating an invoice and reserving its sequence number must succeed or fail together. The transaction adds code and retry considerations, but protects atomicity and data integrity. Separate writes would be shorter and wrong.

## Domain abstraction

`Money` enforces currency agreement and rounding rules used throughout billing. It represents domain policy, reduces misuse, and provides meaningful reuse. Replacing it with raw decimals would erase a boundary rather than simplify the system.
