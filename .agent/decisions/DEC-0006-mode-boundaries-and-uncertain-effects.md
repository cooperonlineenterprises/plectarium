---
{
  "schema_version": "harness.decision.v1",
  "id": "DEC-0006",
  "status": "accepted",
  "previous_status": "proposed",
  "title": "Adopt layered enforcement and truthful recovery across deployment modes",
  "created_at": "2026-09-26",
  "authority_source": "Current operator architecture decision-pass request permits bounded local design adoption; production, legal, provider, release and named-owner evidence gates remain binding.",
  "supersedes": null,
  "successor": "DEC-0008"
}
---

## Problem, constraints and comparisons

The same independent capability must remain understandable and bounded when local,
remote, offline, faulty or malicious components differ. Suite ADR-004/006,
family effect/authority invariants and all mature-v1 modes remain mandatory.

| Choice | Alternatives and tradeoffs | Selected answer |
|---|---|---|
| Enforcement | Trust capability declarations (ineligible); control-plane-only checks (cannot constrain escaped tools); checks at CP, runner, capability and OS/provider boundaries (more qualification) | Layered enforcement with explicit trusted computing base and refusal where a required control is unavailable |
| Retry after lost response | Blind retry (duplicates effects); never retry (unnecessary failure for replay-safe work); hold/reconcile then retry only with replay-safety or durable receiver idempotency | Hold and reconcile unknown effects; preserve late evidence and each attempt |
| First release modes | Local-only mature v1 (conflicts with accepted target); hosted-only (violates independent offline use); staged proof followed by all accepted mature-v1 modes (more release work) | Local S2 checkpoint; retain local/hosted/private/customer-controlled/air-gapped mature-v1 commitments |

Per-mode identity, credential, storage, update, export/recovery and signing
alternatives are in [technology-options](../../docs/architecture/2026-09-26/technology-options.md).
This additive design reaffirms approved meaning. Any new attempt/effect wire
annotation or transfer profile is a proposed successor implementation task,
not an undocumented edit to current job/air-gap schemas.

## Adopted and qualified choices

**A07 Provisional:** authenticate/authorize tenants and exact plan/effects at CP;
revalidate leases and credentials at the runner; check request/permission semantics
in the capability; enforce filesystem/process/network/resource/database/browser
limits at OS/VM and tool/provider controls. Compromised privileged hosts are an
explicit boundary: revoke, fence, quarantine and recover, not claim self-repair.
Use stronger VM isolation for hostile multi-tenant execution pending actual
containment tests. No sandbox or platform is qualified by the design.

**A08 Accepted:** retain at-least-once delivery, immutable attempts, idempotency,
monotonic fences and compare-and-set control state. An effect can succeed before
its report; lost contact, timeout or cancellation does not prove no effect.
Hold unresolved work, reconcile exact external receipts and retry only within the
accepted replay rule. A downstream idempotency guarantee must be durable and
bound to the same operation/request, not a transient queue key. No blind replay
or generic exactly-once claim. A detailed versioned unknown-effect annotation is
**Proposed** for the owning job/attempt contract; existing enums stay unchanged.

**A09 Accepted:** the first mature supported release includes all accepted modes,
with exact platform/BOM combinations qualified separately. The local/offline path
needs no hosted account and no hidden network/bootstrap fetch. A local preview
is clearly staged and does not weaken the release target. Exact installation,
trust and recovery acceptance remains outstanding.

**OQ-002 Provisional:** local OS principal and explicit local tenant offline;
configured standards-based OIDC provider with code/PKCE for multiuser clients;
suite-owned explicit permission-subset/resource policy behind a narrow port.
Prefer organizational identity federation over hosting an identity service for
every installation. Concrete production provider/client/enrollment remains an
operator decision backed by qualification; no default hosted-account dependency.

**OQ-004 Proposed:** retain accepted integrity/state preservation for all results; recommend admitted signatures for release
and remote trust-boundary transfers; authenticated enrolled runners; hardware
attestation only for a justified threat/profile. The new mandatory signing/attestation profile requires Security/Provenance review,
family-compatible formats and the named CI/Octon/offline-verification evidence
before adoption. Key custody and mode support remain unqualified. This is a
suite consumption proposal, not a mandatory family signing policy or permission.

**OQ-007 Proposed:** explicit offline root bootstrap, verified release/update
closure and separate plan/approval/execution/result transfer bundles with replay,
expiry, restore and rollback protection. Accept the transfer contract through
its owning schema/security process before implementation as the source requires.
No key generation/enrollment or wire migration is performed here.

## Evidence, failure cases and next work

The disposable crash-boundary experiment in technology-options demonstrates a
specific external-effect/reporting gap; it is not process containment or distributed
exactly-once proof. Primary-source standards justify protocol candidates, not the
safety of an unimplemented adapter. SC3 and the A07/OQ-007 failure tables cover corrupt
archives, cross-tenant references, stale leases, replay, lost clocks/keys, revoked
trust, missing tools and cancellation races.

Owner: suite Security, Identity, Runner and Operations roles; capability/tool
and environment owners retain their own controls. SB-02 through SB-05 and SB-08
specify contract reviews, adversarial tests, offline/bootstrap and mode recovery
criteria. Reconsider if a provider cannot enforce exact scope, offline trust
cannot meet the declared validity window, or isolated deployment cannot meet the
workload/cost envelope. Use an explicit successor for any changed accepted
permission/lifecycle meaning; never hide it in an implementation default.
