---
{
  "schema_version": "harness.decision.v1",
  "id": "DEC-0005",
  "status": "accepted",
  "previous_status": "proposed",
  "title": "Adopt source-change review workflow and standalone parity requirements",
  "created_at": "2026-09-26",
  "authority_source": "Current operator architecture decision-pass request permits bounded local design adoption; production, legal, provider, release and named-owner evidence gates remain binding.",
  "supersedes": null,
  "successor": null
}
---

## Problem, outcome and comparison

A cohesive suite must make a real user task easier without replacing domain
engines or turning discovery into an account/runtime dependency. The user is a
maintainer reviewing an exact source change against declared requirements.

| Option | Advantages | Disadvantages / selection |
|---|---|---|
| Catalog and installation dashboard only | Small first surface, useful navigation | No complete evidence outcome; insufficient as the first useful product workflow |
| Change review using Verity/Titra then Ortha | Exercises static, execution and conformance evidence; fits first-three family sequence and human review | Needs real producer/import profiles; selected first useful composed workflow |
| Full release assessment with all specialists and Sibyl first | Broad release-owner value | Adds many unqualified interfaces and policies before the basic path; later extension |

The S2 checkpoint still proves one qualified capability end to end, including
adverse outcomes. The useful composed workflow follows qualified contracts and
interfaces; mature v1 retains all S3-S5 mode and hardening commitments. Fixtures
and current implementation convenience do not select the supported BOM.

Detailed scenarios/options for A01-A06, OQ-001 and OQ-008 are in
[workflow-options](../../docs/architecture/2026-09-26/workflow-options.md).
[Baseline](../../docs/architecture/2026-09-26/baseline.md) records controlling
sources and observed-versus-intended conflicts. This is additive to DEC-0002 and
packet ADR-001..006; no prior accepted meaning is superseded.

## Adopted design

- **A01 Accepted:** source-change review is the first useful composed outcome.
  Verity owns code evidence; Titra owns verification; Ortha owns requirement
  mappings/conformance. Sibyl is a later release-policy consumer.
- **A02 Accepted:** equivalent producer/version, subject/input, config,
  permissions, environment/tool/data and limits use one engine and preserve
  native results, completion, provenance and diagnostics. Presentation, job/
  approval metadata, queue delay and coordination overhead may differ.
- **A03 Accepted:** human/external harness chooses work and retains consequential
  authority; Plectarium coordinates explicit authorized steps; capabilities
  author domain plans/conclusions and may propose evidence needs. Material
  additional work needs new plan/approval. No suite semantic arbitration or
  result-triggered downstream authorization.
- **A04 Provisional:** qualified subject/config/environment/scope profiles and
  producer material-change semantics determine applicability; preserve partial,
  stale, conflicting, missing and unknown states. This selects acceptance
  design, not a new universal subject schema or proven interoperability.
- **A05 Accepted:** family, producers and suite version/release independently;
  exact compatibility profiles and consumer-owned migrations preserve originals,
  active locks and rollback evidence. Version similarity is not support.
- **A06 Accepted:** reaffirm existing family stabilization/extraction thresholds;
  use conformance evidence before any SDK. No suite decision can promote family
  contracts, provider semantics or a shared runtime.

OQ-001 remains **Proposed** for public names. Prefer the Plectarium product name
with a independently named suite entry point and publisher-qualified packages;
final coordinates need collision, ownership, routing and migration review.
The internal Python namespace remains internal, not a reservation.
OQ-008 remains **Deferred for evidence** for the initial supported BOM: select
only exact implemented distributions/profiles after conformance; preserve the
empty/unassessed support position meanwhile. Prefer the first-three workflow
sequence, but do not label any current fixture version supported.

## Evidence, acceptance and consequences

The family's established one-engine/independence and suite boundary decisions
are reaffirmed after checking their alternatives. The design comparisons add
missing workflow, installation and operational detail. Native producer profiles
currently differ (legacy/pre-v3/qualified); source hashes or short schema IDs
cannot hide this mismatch. See workflow-sources.json and family analysis.

Acceptance requires clean standalone install with the suite/account/network
absent for offline operations; direct/suite parity for exact comparable inputs;
round-trip preserved admissible bytes/provenance; producer redaction before
canonicalization and rejection of known secret-bearing input from normal
storage/logs/index/export/backup (any sanitized successor has a new identity);
meaningful denied/missing tool results;
explicit case/revision/config/scope mismatch; independent failure visibility;
and a human decision informed by attributable evidence rather than a synthesized
suite verdict. A suite upload failure cannot erase a valid local bundle.

Owner: suite Product/Architecture with capability owners for domain/import
contracts. Cost: explicit compatibility profiles, test corpus and specialist
views rather than one flattened result model. SB-01, SB-02, SB-06, SB-07 and
SB-10 in the suite backlog define the next work and qualification criteria.
Reconsider on demonstrated user-workflow misfit, inability to preserve a domain
meaning, material migration cost or a qualified capability better suited to the
S2 path. Accepted intent changes require a successor; no consumer pin is changed.
