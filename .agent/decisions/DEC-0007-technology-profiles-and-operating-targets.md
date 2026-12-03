---
{
  "schema_version": "harness.decision.v1",
  "id": "DEC-0007",
  "status": "accepted",
  "previous_status": "proposed",
  "title": "Adopt provisional technology profiles and evidence-based operating targets",
  "created_at": "2026-09-26",
  "authority_source": "Current operator architecture decision-pass request permits bounded local design adoption; production, legal, provider, release and named-owner evidence gates remain binding.",
  "supersedes": null,
  "successor": null
}
---

## Problem and decision criteria

Choose a maintainable control plane for independent local/offline use and the
accepted multiuser/remote modes. Workflow/parity, exact authority, durability,
tenancy, portability, operational effort and total cost precede vendor choice.
Existing Python contract code is migration evidence, not a target-architecture
mandate. The accepted modular boundary and out-of-process capabilities remain.

| Concern | Credible alternatives | Preferred direction and tradeoff |
|---|---|---|
| Application runtime | Python, Go, TypeScript | Provisional Python services/CLI; contract/data tooling and small deployment team fit, weighed against runtime packaging and concurrency/portability cost |
| Local state | PostgreSQL everywhere; embedded transactional store | Patched pinned SQLite on local disk plus filesystem CAS; lower offline administration, but single-host contention/backup needs qualification |
| Multiuser state | Embedded shared-file DB; managed/local PostgreSQL | PostgreSQL transactional state; shared-file embedded DB is excluded for multi-host coordination |
| Work delivery | Broker first; database work/outbox; in-memory only | Transactional outbox/leased DB work first; simpler atomic ownership and recovery, with broker extraction only for measured scaling/fanout/isolation need |
| Object data | Mutable DB blobs everywhere; filesystem only; content store port | Filesystem local and S3-shaped port remote; preserves byte identity, but exact provider semantics need tests |
| Operating budgets | Invent public promises now; omit targets; candidate measurable budgets | Proposed engineering targets and sensitivity envelope now, measured owner-approved service commitments later |

Full option comparisons, source claims, candidate workload values, sensitivity
and bounded measurements are in [technology-options](../../docs/architecture/2026-09-26/technology-options.md).

## Adoption limits and question dispositions

**OQ-003 Provisional:** adopt mode-specific transactional/content-store ports and
DB-backed work delivery as the preferred design. Exact supported versions,
distributions/providers and isolation are follow-up qualification choices. A
content-addressed name alone does not enforce tenant access or immutability.
The local design forbids network-filesystem SQLite as multi-host authority.

**A10 Provisional:** adopt the investigation envelope and decision criteria,
including distinct control-plane and capability budgets. Candidate p95 latency,
load/retention/storage, runner/concurrency, recovery and platform targets are
explicitly targets/estimates; no production benchmark or cost promise exists.
The smallest distinguishing prototype supports only its observed properties.
Reevaluate runtime/store/broker choices on measured workload and total maintenance,
security, packaging or operating costs, not familiarity or raw feature counts.

**OQ-006 Deferred for evidence:** numeric committed SLO/RPO/RTO require measured
workload, failure/recovery exercises, dependency budgets and Product/Operations
acceptance. Candidate engineering targets do not satisfy that source gate.

**OQ-005 External decision required:** choose explicit policy with tenant/mode
configuration and truthful retention/purge/legal-hold records. Product, Privacy
and qualified Legal owners must select actual durations, residency and holds
from customer/jurisdiction requirements. Neither arbitrary forever retention
nor an invented universal deletion timer is adopted. Local synthetic development
can use a user-chosen output directory and explicit manual purge; sensitive or
organizational pilot admission requires a configured policy first.

This is an additive implementation direction, not a schema/pin/dependency change.
No supported runtime, service, platform, cost, SLO or production state is claimed.

## Evidence, examples and acceptance

The stdlib experiment uses temporary data and records interpreter/SQLite versions.
The inspected ambient SQLite has an upstream-described WAL defect; the experiment
uses rollback-journal mode. A patched pinned runtime and workload/power-loss/
concurrency tests are prerequisites, not optional footnotes. No dependency was
installed/upgraded in this pass.

Acceptance: a clean offline local installation and restore; common state/byte
semantics across local and multiuser stores; tenant/job atomicity, lost-ACK and
stale-fence tests; object conditional-write/digest failure cases; bounded resource
measurements and total-cost estimates over the declared workload; exact platform
install/update/uninstall/recovery checks. A replicated control database with
unreplicated content cannot claim zero evidence-loss RPO.

Owner: suite Architecture/Operations and Product, with Security/Privacy/Legal
for their commitments. SB-03, SB-05, SB-08, SB-09 and SB-10 define dependencies,
measurements, legal/owner decisions and release gates. Reconsider on sustained
contention/backlog, mandatory unavailable platforms, unacceptable operational
burden, provider semantics divergence or measured requirement failure. Material
accepted-intent changes use successors; original data and active release locks
must survive migrations and rollback.
