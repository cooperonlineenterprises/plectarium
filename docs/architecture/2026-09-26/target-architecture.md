# Selected target architecture

> **Independent verification update:** read this design with
> [DEC-0008 corrections](verification/design-corrections.md) and the
> [prioritized verification handoff](verification/follow-up.md). Original
> pre-correction bytes are preserved in verification/history. Design adoption
> remains separate from implementation and qualification.

Design pass dated 2026-09-26. Adoption is scoped by suite DEC-0005, DEC-0006
and DEC-0007 and the per-question dispositions in the coverage register.
This is intended architecture, not an implemented service or support claim.
The existing charter, invariants, schema versions, immutable family pin and
mature-v1 release gates remain controlling.

## Product outcome and stages

The selected complete composed outcome is a **source-change review evidence package**
for a maintainer/reviewer: exact revision and declared requirements, Verity's
code evidence, Titra's bounded verification and Ortha's requirement/conformance
assessment, with unresolved gaps plainly visible. The reviewer or an external
CI/harness decides whether to merge or request further work. Plectarium makes
the inputs, approval queue, progress and evidence understandable together.
Sibyl's candidate/policy-specific release assessment is a later extension.

This is selected over a catalog-only first product (insufficient task outcome)
and a full release/production workflow first (too many unqualified interfaces
and effect boundaries). Detailed comparisons and traces are in
[workflow-options](workflow-options.md). The stages remain:

1. **S1:** implement and qualify security, identity, catalog, policy, jobs,
   artifacts, runner and compatibility contracts.
2. **S2 checkpoint:** one actually qualified capability distribution traverses
   the complete request/plan/approval/runner/result path and adverse outcomes.
   Choose the distribution on evidence; a design fixture is not a supported BOM.
3. **S3 useful composed experience:** the source-change workflow with qualified
   producer-profile transformations, CLI/API and accessible web projections;
   add the specified deployment modes without changing domain semantics.
4. **S4/S5 supported mature v1:** pass every retained hardening/release gate and
   the exact all-mode/platform/BOM matrix. A local preview is labelled preview,
   not a smaller mature v1 quietly substituted for the accepted target.

## Ownership and execution boundaries

```mermaid
flowchart TD
    H[Human or external harness: intent and authority] --> UI[Suite web / CLI / API]
    UI --> CP[Modular suite application services]
    CP --> CAT[Catalog and exact compatibility profiles]
    CP --> POL[Identity and plan-bound policy decisions]
    CP --> JOB[Jobs, attempts, leases and reconciliation]
    CP --> ART[Immutable results, lineage and audit]
    POL --> JOB
    JOB --> RUN[Isolated runner and constrained tool adapters]
    RUN --> CAP[Independent capability CLI / pinned OCI artifact]
    CAP --> RES[Native durable result and completion]
    RES --> ART
    ART --> H
    FAM[Externally pinned family contracts] -. schema / identity .-> CAT
```

Plectarium owns application coordination and a deterministic scheduler for
explicit steps. It does not choose hidden investigative steps or implement a
generic autonomous planning engine. A human/external harness chooses a reviewed
workflow and may delegate bounded scheduling through an explicit mandate.
Capabilities author domain plans and interpretations; new evidence collection
with materially different scope/effects requires a new plan and authority.
Disagreements stay attributable. A qualified domain consumer can derive its own
conclusion with lineage; the suite cannot replace conflicting conclusions with
an unlabelled consensus or convert evidence into permission.

All suite interfaces share the same application-service contracts. Capabilities
remain separate products and out-of-process dependencies. The family owns
only narrow contracts and conformance, never suite storage, orchestration or
capability-domain tables. No shared runtime is extracted by this pass.

## Equivalent direct and suite behavior

Compare equivalent request, artifact version/digest, subject and scope,
configuration, environment, tool/data versions, accepted permissions and
resource limits. The capability uses one engine and produces its native result,
domain conclusion, completion, limitations and provenance in both paths.
For admissible evidence, the suite preserves those bytes and binds only additional tenant, job, attempt,
approval, location and verification records. It does not normalize away domain
differences or pretend volatile run timestamps are identical semantic content.

Installation uses explicit, version-pinned capability distributions. Static
discovery never executes installers. A missing or incompatible dependency is a
bounded diagnostic in both paths. A clean standalone installation must execute,
inspect and export its result with Plectarium absent and network denied for an
offline operation. Optional providers/tools can legitimately change coverage;
their absence is explicit, not loss of an undocumented suite-only engine.
Troubleshooting exposes native diagnostics and exact versions alongside suite
queue/lease/upload failures. Queue delay, storage/audit overhead, identity
verification and richer presentation are legitimate suite differences.

## Corrected cross-component responsibilities

ADR-008/DEC-0008 adds the independently enforced bootstrap invocation before an
untrusted capability can produce its plan; couples deduplication admission
horizons to retained state; requires recovery authority and privacy restrictions
outside the restored failure domain or refusal; and serializes artifact publication
with GC/deletion. Suite-owned trust objects have their own adoption tracks, while
family producer-policy and actual host-integration gates remain separately owned.
The exact L0-L5 local S2 dependency slice and the narrower Titra-to-Ortha preview
are in the corrective handoff. These are design obligations, not new wire formats
or implemented guarantees.

## Subject binding and evolution

The comparison basis includes the capability's domain-specific subject identity,
source revision and dirty patch where relevant, configuration/requirement/policy
digests, tool/data dependencies, environment/workload and requested/observed scope.
A profile identifies which dimensions are material to that operation; it is not
a new universal family domain schema. Producer bytes, schema provenance and
consumer transformation version/digest remain available.

Results form an evidence graph with explicit compatibility and freshness checks.
Different revisions, unknown mappings, partial coverage, missing inputs, expired
trust or stale material dependencies cannot become a complete favorable answer.
Valid negative findings and a complete execution remain independent. A passed
test and a static candidate are not automatically logically contradictory;
claim/scope mappings are domain-owned and must justify the relationship.

Exact release coordinates include distribution and contract digests. Family,
capabilities and suite release independently. A signed or hash-valid object is
not thereby semantically compatible or supported. Consumers admit exact profiles;
unknown combinations are quarantined/unassessed. Explicit migrations retain
original bytes and transformations, test semantic preservation and have a
rollback plan. Active jobs retain their original locks. Software rollback cannot
undo an external effect, revive a revoked trust root or silently down-convert an
unsupported result.

## Security and uncertain effects

Control-plane authorization covers tenant-scoped metadata, bytes, caches, index,
queue, result lookup, approvals and runner leases. The runner revalidates the
exact plan/grant, obtains short-lived credentials through a broker and applies
an operation-specific isolation profile. The capability verifies its request
and permissions; underlying tools must also be constrained by OS/VM, resource,
filesystem and egress enforcement. A declaration is not enforcement. Producers redact secrets before canonical
evidence/signing; known secret-bearing input fails normal storage/ingestion/export,
with secret-free incident metadata and separately authorized credential response.
Any admissible sanitized result gets a new attributable content identity; ordinary
view masking cannot justify persisting leaked credentials. Test raw/native leaks
across catalog, logs, indexes, exports and backups without claiming perfect secret
detection. Nonsecret sensitive bytes remain policy-restricted. Faulty or
malicious capability/tool code is treated as adversarial; a trusted privileged
runner/host compromise is a separate threat requiring credential revocation,
quarantine and infrastructure response, not a promise the capability can repair.

At-least-once delivery is retained. Transactional state/outbox, idempotency keys,
immutable attempts, lease epochs and compare-and-set terminalization protect
control state. They do not make arbitrary external effects exactly once.
An allowed tool operation may complete before reporting fails. In that case,
hold the attempt as an unresolved outcome, quarantine late data as needed,
reconcile with an authoritative external receipt or explicit operator evidence,
and retry only when replay-safety or durable downstream idempotency is proven.
Cancellation acknowledgement/process termination does not prove that no earlier
effect occurred. Cancellation, effect outcome and capability completion are
separate facts.

The accepted job schema has no unknown-outcome enum. The recommended detailed
attempt/effect annotation is a **proposed versioned contract follow-up**; this
pass does not insert a state into the existing wire format. The current safe
interim rule is hold/reconcile, never invent successful cancellation or an
effect-free retry. Acknowledged writes and failed uploads are separate recovery
cases. Restores advance fencing epochs and do not reissue historical authority.

## Technology and deployment profiles

Preferred technology directions are provisional and dependent on the stated
workload/qualification evidence, with comparisons in
[technology-options](technology-options.md):

| Concern | Selected bounded direction | Qualification condition |
|---|---|---|
| Application services | Python modular services and suite CLI behind typed ports | Clean-host packaging, isolation and workload measurements; no mandate on capability languages |
| Local control state | Patched/pinned SQLite on local disk plus filesystem content-addressed storage | Transaction/concurrency/power-loss/backup tests; no shared-filesystem multi-host database |
| Multiuser state and work delivery | PostgreSQL with transactional outbox/leased work records | Tenant authorization, locking/recovery and measured load; separate broker only for demonstrated need |
| Remote bytes | S3-shaped immutable object-storage port | Exact provider conditional-write/checksum/consistency behavior, no assumed equivalence of all compatible providers |
| Identity | OS principal and explicit local tenant offline; OIDC authorization-code/PKCE for multiuser interfaces | Revocation/session/approval-role tests; identity-provider enrollment separately owned |
| Policy | Suite-owned explicit resource checks and permission-subset evaluator | Adversarial corpus; external policy engines only through a bounded port |
| Runner trust | Enrolled authenticated runner with plan-bound grants; stronger isolation for hostile multi-tenant execution | Actual sandbox/VM containment evidence; attestation requirements are threat-specific |
| Updates and offline transfer | Explicit signed release/update graph and independently approved execution/result bundles | Bootstrap trust, replay/rollback/expiry/recovery and accepted transfer contract |

The local path has no hosted-account requirement. Signed packages, schemas,
capability distributions and declared dependencies can be supplied offline;
execution does not fetch missing tools or silently renew trust. A user controls
update/import explicitly. Hosted, private-runner, customer-controlled and
air-gapped modes have distinct operational packaging and trust bootstrap, but
share domain, identity, authority and completion meanings. Offline operation
cannot magically obtain newer revocation information: validity windows, admitted
trust snapshots and refusal/renewal conditions must be explicit.

The recorded SQLite experiment uses rollback-journal mode. An inspected ambient
SQLite version is not qualified for WAL; the primary-source WAL fix and the
patched-runtime prerequisite are documented in the technology analysis. No
runtime dependency was upgraded here.

## Remaining commitments

Numeric engineering budgets are proposed test targets, not measured service
guarantees. SLO/RPO/RTO commitments require workload measurements and the named
owners. Retention duration, residency, legal hold, public namespaces, licensing,
production-read privileges, production trust roots and a supported suite BOM
remain explicit gates. No packet similarity, current code language, agent
agreement, prototype, valid signature or passing structural check discharges
those gates. Each has an owner, next action and completion criterion in the
question register and owning backlog.
