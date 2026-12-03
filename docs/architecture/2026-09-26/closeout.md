# Architecture decision pass closeout

Date: 2026-09-26 (operator local date). Owners: Plectarium suite TASK-0006 and
Plectarium Capability Family TASK-0015. All 30 available scoped questions have
been analyzed and dispositioned. Required source files were present. Design
adoption is complete within the user mandate; implementation and qualification
remain separate, explicitly handed-off work.

## Deliverables

- [Complete register](question-register.md), with canonical JSON, source IDs,
  owning decisions, options, owners, next actions and resolution/reconsideration.
- [Target architecture](target-architecture.md), [baseline](baseline.md), and
  [workflow traces/options](workflow-options.md).
- [Technology comparisons and reproducible X1 model](technology-options.md).
- [Suite follow-up](backlog.md) and
  [family follow-up](../../../../../plectarium-family/repo/docs/architecture/2026-09-26/backlog.md).
- Suite DEC-0005..0007 and family DEC-0007..0009: six accepted owning records
  whose bodies distinguish adopted interim/provisional design from gated final
  recommendations. Original accepted records and schema/pin bytes are preserved.

## Dispositions and selected architecture

| Disposition | Questions |
|---|---|
| Accepted | FQ-008, FQ-009, A01, A02, A03, A05, A06, A08, A09 |
| Provisional | FQ-003, FQ-007, OQ-002, OQ-003, A04, A07, A10 |
| Proposed | FQ-004, FQ-005, OQ-001, OQ-004, OQ-007 |
| Deferred for evidence | FQ-001, FQ-002, FQ-006, FQ-010, FQ-011, OQ-006, OQ-008 |
| External decision required | FQ-012, OQ-005 |

The preferred first composed workflow is exact-source-change review for a
maintainer: Verity/Titra evidence, then Ortha conformance, with human/harness
merge authority. S2 first proves one qualified capability path. Sibyl is later.
One modular suite coordinates independent engines through pinned contracts;
no shared runtime/SDK or semantic suite engine is introduced. All five accepted
mature-v1 modes remain binding, with account-free offline operation where the
capability operation and dependencies support it.

Provisional technology directions are Python application services/CLI,
SQLite/filesystem local storage, PostgreSQL/DB work-outbox and an object-store
port for server modes, OS-principal/OIDC identity and explicit policy ports.
Actual versions/providers/platforms require qualification. The inspected ambient
SQLite has an upstream-described WAL defect; no WAL qualification or dependency
upgrade is claimed. The prototype used DELETE journal.

Unknown execution effects are held for reconciliation rather than blindly
retried. Effect outcome, reporting, cancellation, job state and capability
completion remain separate. Proposed detailed attempt/transfer wire profiles
need owning review/successor work; no current enum/schema was silently changed.

## Review and evidence

Independent suite architecture/security review found secret-bearing canonical
result handling, missing simpler update-mechanism comparison, and an undefined
scenario reference. All were corrected and rechecked. Independent family review
found an invented-looking signature state and conflated verification dimensions;
both were corrected and rechecked. A separate evidence audit verified X1 bytes,
results and critical primary references; its workload duty-cycle clarification
was incorporated. Final integrated review found no remaining blocking issue.
Review is technical evidence, not owner/legal approval or production qualification.

Executed validation on the source-frozen design candidate:

| Check | Actual outcome |
|---|---|
| Suite contract tests | 31 passed |
| Suite hostile family-pin tests | 10 passed |
| Family harness tests | 15 passed after designated integrity refresh |
| Suite harness tests | 15 passed after designated integrity refresh |
| Family packet validator | Passed, zero errors and warnings |
| Suite packet and immutable family-pin validator | Passed |
| Harness/dossier read-only checks, both repositories | Passed |
| Coverage, references, anchors and adoption records | Passed for all 30 unique questions |
| Contract demonstration | Passed; structural receipt, unknown breaking version refused |
| X1 disposable transaction/effect model | Assertions passed; blind retry produced two simulated effects with zero success reports |
| Protected source comparison | 39 pre-existing schema/pin/decision/source/test/dependency files unchanged |
| Original question text | Recovered byte-for-byte after removing dated navigation additions |
| Whitespace checks | Passed in both repositories |

The first harness runs had three freshness failures each before generated
integrity was refreshed; their raw logs are retained, and the reruns passed.
No tests were weakened. Packet link confinement is retained: packet question
routing uses explicit owner-qualified text, while repository READMEs/register
provide clickable links. No validator was relaxed to admit escaping links.

Post-closeout administrative metadata changes receive the designated final
harness refresh and read-only checks. Exact latest command results and source
fingerprints are recorded outside tracked source in each project home's
`local/architecture-decision-pass/final-verification.json`, avoiding a
self-referential receipt. EVD-0013 (suite) and EVD-0024 (family) record bounded
validation; REV-0013 and REV-0011 record reviewed sources and corrections.

## Outstanding work and exact external decisions

- Real producer/consumer, provider and four-host integrations; production-read
  pilots; signing/attestation and offline transfer qualification; field/completion
  stabilization and any shared extraction remain gated by their original evidence.
- Public names are selected directions, not reservations or ownership. The suite
  supported BOM remains empty/unassessed until exact real artifacts qualify.
- Product/Operations must set numeric service commitments from measured load,
  failure/recovery and cost. Engineering objectives are not SLAs or benchmarks.
- **FQ-012:** Project Owner and qualified legal/IP reviewer must approve exact
  outbound, contribution and generated-output terms after rights/notices inventory;
  Apache-2.0 is the preferred recommendation, not an adopted license.
- **OQ-005:** Product/Privacy/qualified Legal and tenant owners must approve the
  per-data-class retention, residency, hold, purge, export and backup policy matrix.
  No unsupported duration, region or legal obligation is invented.

Every item has an owner, dependencies and completion criterion in the backlogs.
No immediate question blocks finishing this bounded decision pass. Future
implementation, pilots, credentials, publishing and production effects need their
own scoped work and authority. No hidden assumption is treated as approval.

## Changes and effects

The [changed-file inventory](change-inventory.json) lists every owning-repository
path, including generated integrity. Changes are local and uncommitted in the
two owning repositories. They include
analysis/source ledgers, the single coverage register and its small validator,
architecture/scenario/backlog documentation, six decisions, task/evidence/review/
state records, question/README routing and designated generated integrity.
A reversible prototype and raw logs live only in suite/project-local evidence;
its exact source/result is also documented for reproduction. No capability code,
consumer pins, schema bytes, license, dependency, service, remote repository,
production resource, publication or deployment was changed. Public primary-source
and package-registry reads were the only network effects.
