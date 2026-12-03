# Runner Coordination and Execution Profiles

## Runner identity and registration

A runner has tenant/ownership scope, protocol version, supported platforms,
exact capability distributions, profile support, region/network attributes,
attestation state, and freshness. Registration advertises capability; it does
not grant a lease or permission.

## Pull and lease protocol

The domain-execution leases below follow canonical plan approval. The separate
fixed bootstrap admission in ADR-008 allows only bounded planning/dynamic
discovery/doctor invocation before that plan exists. It is independently
caller/policy-authorized and enforced, not a substitute for plan approval.
Actual bootstrap representations require versioned contract acceptance first.

Private runners should use authenticated outbound polling or streaming where
practical. A lease binds tenant, job, attempt, plan digest, coordinate,
execution profile, permission decision, credential references, fencing token,
TTL, heartbeat interval, output limits, and upload targets.

Runners must reject mismatches, expired/revoked leases, unsupported profiles,
unknown coordinates, or broader permissions. Heartbeats carry status and
bounded metrics, not secrets or arbitrary log content.

Each offered profile must define start-admission ordering, its actual revocation
observation/acknowledgment bounds, credential/lease deadlines and partition refusal.
Delayed starts after effective expiry refuse. Disconnected profiles cannot claim
knowledge of later remote revocation; admitted snapshots/windows and trusted
clock/recovery prerequisites must be explicit. Missing required facts deny the
dependent execution. Surviving processes/effects need containment/reconciliation,
not a claim that lease expiry or cancellation undid prior work.

## Required profiles

- `offline_read_only`: no project execution or network; bounded reads/outputs.
- `sandboxed_project_execution`: accepted project commands in a confined environment.
- `browser_execution`: declared origins, storage, downloads, network, and browser lifecycle.
- `private_network_observation`: explicit destinations/data categories and no ambient egress.
- `controlled_resource_read`: least-privileged infrastructure/database/production observation with writes unsupported.

Profiles are declarative contracts with platform-specific enforcement and
negative tests. No evidence profile supports infrastructure apply, database
write, deployment, publication, or arbitrary communication.

## Credentials

Leases carry opaque references. Runners redeem them just in time under exact
audience/scope/TTL and must not echo values. Revocation, failed redemption, and
unexpected credential use are visible terminal or limitation states.

## Recovery

Lost heartbeat causes lease expiry and reconciliation, not immediate
assumption of process death. Retry requires replay-safe declaration or renewed
approval. Orphan uploads remain quarantined until bound to a valid attempt.
