# Request, Capability Plan, and Approval

## Request

A request binds tenant, requester, exact capability coordinate, operation,
subject identity, scope, desired outputs, constraints, and idempotency key. It
contains no authority to execute.

## Capability-authored plan

### Separately admitted bootstrap invocation

Before any untrusted planning/dynamic-discovery/doctor code runs, the caller's
actual policy/authority must admit a fixed bootstrap invocation as specified in
`design/adr/ADR-008.md`. Runner/OS enforcement binds exact artifact/runtime,
immutable request/input digests, argv, sanitized environment/profile, readable
mounts, output/resource limits, principal/tenant and expiry. Default planning
denies network, credentials, project commands and arbitrary child execution.
An unavailable required control causes refusal, never ambient application access.

Bootstrap admission and later domain-plan approval are non-interchangeable.
The capability's plan output cannot widen bootstrap authority or authorize its
requested specialist/tool effects. Material preparation needs its own separately
reviewed bounded operation. The exact bootstrap protocol/fields remain a versioned
implementation prerequisite; no existing wire object is silently reinterpreted.

### Plan used for specialist execution

The selected capability produces the canonical plan. Plectarium stores its
bytes immutably and records schema ID, SHA-256 content identity, capability
coordinate, request digest, subject/scope digest, requested permissions,
providers/tools, network/credential categories, outputs, limits, expected
limitations, and replay-safety declaration.

Plectarium may display a normalized summary but cannot change the plan. Any
material substitution—coordinate, tool/provider version, subject, scope,
permission, network, credential, profile, output semantics, or replay
rule—requires a new plan digest and review.

## Approval

An approval record identifies actor, authoritative policy/human sources, exact
plan digest, accepted permission subset, constraints, effective time, expiry,
and decision:

```text
approved
approved_with_narrowing
denied
expired
revoked
```

Accepted permissions must be a subset of requested permissions. An approval
does not authorize downstream action beyond executing the bound plan.

## TOCTOU defense

Scheduling and lease issuance revalidate request, coordinate, plan digest,
approval, permission subset, subject/scope binding, profile, expiry, tenant,
runner compatibility, and revocation. A mismatch returns to review or fails
truthfully; it is never patched in place.
