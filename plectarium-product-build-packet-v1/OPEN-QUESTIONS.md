# Plectarium Open Questions

<!-- decision-pass-2026-09-26:routing -->
Current question routing is maintained by the bounded 2026-09-26 architecture
pass. Original question text, original OPEN QUESTION labels and required evidence
below are preserved as the baseline; dated dispositions identify the current
answer. Accepted interim rules do not close outstanding implementation,
stabilization, review or external-owner gates. No normative schema or consumer
pin is changed by these navigation updates.

Complete register: `repo:docs/architecture/2026-09-26/question-register.md`.
The repository-root README provides clickable navigation; packet-local link
confinement is preserved.
<!-- /decision-pass-2026-09-26:routing -->

Each question may proceed only within the stated boundary. None is silently
answered by packet structure.

<a id="OQ-001"></a>
## OQ-001 — Package, binary, and protocol names

<!-- decision-pass-2026-09-26:OQ-001 -->
**Current disposition (2026-09-26): Proposed.** Prefer eventual suite binary plectarium and verified publisher-qualified packages; retain internal IDs and avoid speculative aliases.

Owning decision: `repo:.agent/decisions/DEC-0005-source-change-workflow-and-semantic-parity.md`; Options/evidence: `repo:docs/architecture/2026-09-26/workflow-options.md#OQ-001`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-10`.
<!-- /decision-pass-2026-09-26:OQ-001 -->

- Owner: Product and Interface Owners
- Evidence: collision, ecosystem, migration, and usability review
- May foundational implementation proceed? Yes, using explicit internal IDs.

<a id="OQ-002"></a>
## OQ-002 — Authentication and policy providers

<!-- decision-pass-2026-09-26:OQ-002 -->
**Current disposition (2026-09-26): Provisional.** Use OS principal/local tenant offline and configured OIDC for multiuser; deterministic suite policy behind a provider port.

Owning decision: `repo:.agent/decisions/DEC-0006-mode-boundaries-and-uncertain-effects.md`; Options/evidence: `repo:docs/architecture/2026-09-26/technology-options.md#OQ-002`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-02`; Independent verification corrections: `external:plectarium:docs/architecture/2026-09-26/verification/design-corrections.md`.
<!-- /decision-pass-2026-09-26:OQ-002 -->

- Owner: Identity and Security Owners
- Evidence: tenancy model, enterprise requirements, threat model, operational cost
- May foundational implementation proceed? Yes, behind provider-neutral ports.

<a id="OQ-003"></a>
## OQ-003 — Queue, transactional store, and object store technologies

<!-- decision-pass-2026-09-26:OQ-003 -->
**Current disposition (2026-09-26): Provisional.** Use patched SQLite/filesystem locally and PostgreSQL with DB work/outbox plus object-storage port for server modes.

Owning decision: `repo:.agent/decisions/DEC-0007-technology-profiles-and-operating-targets.md`; Options/evidence: `repo:docs/architecture/2026-09-26/technology-options.md#OQ-003`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-05`; Independent verification corrections: `external:plectarium:docs/architecture/2026-09-26/verification/design-corrections.md`.
<!-- /decision-pass-2026-09-26:OQ-003 -->

- Owner: Architecture and Operations Owners
- Evidence: load model, failure tests, deployment modes, portability, cost
- May foundational implementation proceed? Yes, against logical contracts.

<a id="OQ-004"></a>
## OQ-004 — Signature and runner-attestation requirements by mode

<!-- decision-pass-2026-09-26:OQ-004 -->
**Current disposition (2026-09-26): Proposed.** Prefer local integrity and explicit cross-boundary signing roles; authenticate runners and require hardware attestation only for justified tiers.

Owning decision: `repo:.agent/decisions/DEC-0008-admission-recovery-and-owner-gates.md`; Options/evidence: `repo:docs/architecture/2026-09-26/technology-options.md#OQ-004`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-04`; Independent verification corrections: `external:plectarium:docs/architecture/2026-09-26/verification/design-corrections.md`.
<!-- /decision-pass-2026-09-26:OQ-004 -->

- Owner: Security and Provenance Owners
- Evidence: threat model, trust domains, key lifecycle, offline verification
- May foundational implementation proceed? Yes; checksums and explicit
  `not_present`/`not_checked` states are mandatory.

<a id="OQ-005"></a>
## OQ-005 — Retention, residency, purge, and legal-hold defaults

<!-- decision-pass-2026-09-26:OQ-005 -->
**Current disposition (2026-09-26): External decision required.** Use explicit typed tenant retention/residency/purge/hold policy; invent no universal durations or legal defaults.

Owning decision: `repo:.agent/decisions/DEC-0007-technology-profiles-and-operating-targets.md`; Options/evidence: `repo:docs/architecture/2026-09-26/technology-options.md#OQ-005`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-09`; Independent verification corrections: `external:plectarium:docs/architecture/2026-09-26/verification/design-corrections.md`.
<!-- /decision-pass-2026-09-26:OQ-005 -->

- Owner: Product, Privacy, and Legal Owners
- Evidence: customer needs and qualified jurisdictional review
- May foundational implementation proceed? Yes, with no unsupported default.

<a id="OQ-006"></a>
## OQ-006 — Numeric SLO, RPO, and RTO targets

<!-- decision-pass-2026-09-26:OQ-006 -->
**Current disposition (2026-09-26): Deferred for evidence.** Use candidate engineering objectives for experiments; defer committed SLO/RPO/RTO until measured workload and owner budget decisions.

Owning decision: `repo:.agent/decisions/DEC-0007-technology-profiles-and-operating-targets.md`; Options/evidence: `repo:docs/architecture/2026-09-26/technology-options.md#OQ-006`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-09`; Independent verification corrections: `external:plectarium:docs/architecture/2026-09-26/verification/design-corrections.md`.
<!-- /decision-pass-2026-09-26:OQ-006 -->

- Owner: Product and Operations Owners
- Evidence: measured workload, dependency budgets, recovery exercises, cost
- May foundational implementation proceed? Yes; instrumentation precedes claims.

<a id="OQ-007"></a>
## OQ-007 — Local and air-gapped key/bootstrap experience

<!-- decision-pass-2026-09-26:OQ-007 -->
**Current disposition (2026-09-26): Proposed.** Prefer explicit verified offline root/update closure and separately approved execution/result transfer with replay/rollback protection.

Owning decision: `repo:.agent/decisions/DEC-0008-admission-recovery-and-owner-gates.md`; Options/evidence: `repo:docs/architecture/2026-09-26/technology-options.md#OQ-007`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-04`; Independent verification corrections: `external:plectarium:docs/architecture/2026-09-26/verification/design-corrections.md`.
<!-- /decision-pass-2026-09-26:OQ-007 -->

- Owner: Distribution and Security Owners
- Evidence: usability, rollback, replay, recovery, and offline threat tests
- May foundational implementation proceed? Only after the transfer contract is accepted.

<a id="OQ-008"></a>
## OQ-008 — Initial supported suite BOM

<!-- decision-pass-2026-09-26:OQ-008 -->
**Current disposition (2026-09-26): Deferred for evidence.** Keep supported BOM empty/unassessed; admit exact real artifacts only after standalone/suite and mode qualification.

Owning decision: `repo:.agent/decisions/DEC-0005-source-change-workflow-and-semantic-parity.md`; Options/evidence: `repo:docs/architecture/2026-09-26/workflow-options.md#OQ-008`; Next action/acceptance: `repo:docs/architecture/2026-09-26/backlog.md#SB-10`.
<!-- /decision-pass-2026-09-26:OQ-008 -->

- Owner: Release Owner and capability maintainers
- Evidence: implemented capability artifacts and conformance runs
- May foundational implementation proceed? Yes; an empty/unassessed support
  matrix is more truthful than hypothetical compatibility.
