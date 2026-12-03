# Failure, Retry, Idempotency, Cancellation, and Recovery

## Idempotency

An idempotency key is scoped by tenant and operation. It binds the canonical
request digest. Within its admitted horizon, reuse with identical semantics
resolves the existing invocation and any available result; reuse with different
semantics is a conflict and security signal. Purged results remain unavailable,
not permission to execute again. Unknown/expired admission or lost key state
refuses instead of treating absence as a new invocation.

Jobs/Policy and Privacy must couple submission/retry/offline horizons to retained
minimal deduplication identity or an effective issuance-namespace invalidation at
every relevant executor. An empty lookup cannot determine the age of an arbitrary
key; the accepted protocol must make its horizon verifiable or retain sufficient
state for all still-admissible keys. No perpetual or numeric legal retention
default is implied. ADR-008 defines the correction; exact wire/tombstone fields
require versioned contract acceptance and qualification before implementation.

## Retry

Automatic retry is allowed only when the accepted plan declares the operation
replay-safe under identical subject, scope, permissions, profile, and inputs.
Every retry creates a new immutable attempt. Credential-consuming,
controlled-resource, browser, or other side-effect-sensitive work defaults to
renewed review unless explicitly proven replay-safe.

## Failure classes

Distinguish validation, incompatibility, authorization, scheduling, quota,
runner, lease, execution, cancellation, upload, verification, persistence,
and internal failures. Retriability is explicit and never inferred from a
generic error code.

## Partial effects

Unexpected writes, network, credential use, or controlled-resource effects are
security events. Plectarium preserves the exact attempt, stops or quarantines
according to policy, and never retries blindly.

## Recovery

Reconciliation compares transactional state, event history, leases, runner
reports, and uploaded content. Backup/restore must preserve content identity,
tenant authorization, monotonic revisions, fencing epochs, and audit ordering.
Restored stale leases cannot execute.

A stale-but-present restored ledger cannot attest its own currentness. Recovery
requires an authority/high-water outside the rollback domain, or an explicitly
authorized non-reused trust generation admitted by all relevant enforcers.
Otherwise scheduling remains disabled. Reconcile live processes, external
credentials/effects and consumed invocation state; generation reset cannot undo
them. Current deletion/restriction/revocation facts also need an independent
source, or restored content remains withheld from normal access/export. See
ADR-008; a restored key or incremented counter alone supplies no freshness proof.
