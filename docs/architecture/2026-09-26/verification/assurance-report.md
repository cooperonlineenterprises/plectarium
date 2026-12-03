# Architecture verification assurance report

Scope: independent first-principles review of the 2026-09-26 decision pass,
all thirty questions, six original owning decisions and their governing sources.
Three fresh reviewers did not author the original work. The coordinating lead
did author it. The review uses source traces, counterexamples, primary references
and small disposable experiments; agreement is not approval or runtime evidence.

## Conclusion by claim

| Claim | Assurance conclusion |
|---|---|
| Intended independence, narrow composition and ownership | Supported as a coherent design direction. Removal tests retain each specialist's direct operation, native evidence and diagnosis within its scope; missing providers/evidence stay explicit. This does not establish an independently installable release. |
| End-to-end authority and recovery design | The earlier handoff omitted seven material responsibilities/comparisons. Corrected through DEC-0008/ADR-008 and independently rechecked. The logical direction is coherent with explicit owners/refusal conditions; exact new wire protocols, enforcement and real recovery still require their named acceptance work. |
| Adoption and evidence discipline | All 30 answers and six decisions audited. Original gates and all-five-mode mature-v1 commitments remain; suite-owned signing is no longer incorrectly gated by unrelated family/Octon work. No question disposition is promoted by this review. |
| Technology choice | Python, mode-specific SQL/content stores, DB work delivery, OIDC and stronger execution isolation remain credible provisional choices. The evidence does not establish optimality, platform support, staffing fit, cost, performance or production durability. |
| Existing implementation conformance | Limited to the unchanged internal contract/identity library and the exact tests/checks recorded below. No complete suite workflow, cross-capability import or security enforcement implementation is qualified. |
| Operational/security/release qualification | Not established. No actual all-mode deployment, signing/trust ceremony, secure clock, production/provider/host pilot, power-loss/site recovery, customer workflow study, supported BOM, legal conclusion or release readiness was demonstrated. |

## Findings and resolution

Seven findings: **three P1 and four P2**, where priority means before relying on
that design boundary, not a shipped-product exploit. All seven have corrected,
independently reviewed design dispositions; implementation/qualification remains
open in the same register.

| ID | Finding | Current resolution |
|---|---|---|
| VNV-01 / VW-01 · P1 | Planning runs code before its plan-bound authority exists | Separate caller/policy-authorized fixed planning admission and independent confinement; never reusable as later specialist execution approval |
| VNV-02 / VW-02 · P2 | Purge can erase the key binding needed for deduplication | Verifiable admission horizons/issuance namespaces and sufficient retained state or refusal; result purge never means rerun |
| VNV-03 / VT-01 · P1 | Restored state can recreate old authority and lose later restrictions | Independent recovery authority/current facts or explicit authorized reset enforced everywhere; privacy restrictions separately reconciled; otherwise quarantine/refuse |
| VNV-04 / VT-02 · P1 | GC can delete verified bytes before result publication | Shared metadata ownership transitions for publication reservations and deletion claims; immutable object generations; no provider-lifecycle bypass |
| VNV-05 / VA-01 · P2 | Suite trust work inherits unrelated family signing pilots | Separate object/owner/gate tracks; original family producer-policy and actual host-integration pilots preserved |
| VNV-06 / VA-02 · P2 | Local S2 depends on an undefined subset of mature infrastructure | Explicit L0-L5 local dependencies and exit receipts, with later server/remote/customer/airgap branches retained |
| VNV-07 / VA-03 · P2 | Workflow comparison omits a credible narrower preview | Titra-to-Ortha preview and manual baseline compared; full requested three-domain target retained; benefit has a falsifiable reviewer-task criterion |

See [findings register](findings-register.json) for exact original locations,
counterexamples, owners, closure criteria and remaining work. Original reports
record the inspection snapshot, not current closure. Preserved source bytes and
hashes are in [history](history/manifest.json). Corrected current reasoning is in
[design-corrections](design-corrections.md); original decisions' bodies remain
preserved, with DEC-0006 receiving only its limited successor metadata.

## Systems coverage

The [requirements/boundary reconstruction](requirements-and-boundaries.md) derives
minimum mechanisms from outcomes rather than a technology preference. The workflow
review traces installation, static/executable discovery, subject, planning,
approval, execution, native results, verification, interpretation, export and
downstream authority; it applies removal of suite, provider, registry and specialist.

All eleven requested failure classes have explicit entries in the register.
Existing rules adequately distinguish uncertain effect/reporting, cancellation
intent, subject mismatch, stale/partial/conflicting evidence and unknown offline
knowledge. Corrections fill missing bootstrap, deduplication, restore and storage
protocol responsibilities. Actual start/revocation ordering, in-flight access,
host trust and profile-specific expiry/partition behavior remain qualification
requirements; no immediate global revocation or perfect secret detector is claimed.

## Experiments and checks actually performed

The fresh technology probe used **Python 3.13.9, SQLite 3.51.2, Darwin arm64,
DELETE journal, synchronous FULL and fullfsync enabled**. It installed nothing.

- Five owned child processes killed before transaction commit reopened with
  zero job/outbox rows; five killed after commit acknowledgement reopened with
  one job and one outbox row. All ten SQLite integrity checks returned `ok`.
- A deterministic stale-snapshot model reproduced epoch collision, lost consumed
  nonce, rolled-back trust floor and deleted-object resurrection. Independently
  current or explicitly new generations rejected old authority in the model;
  current tombstone reconciliation remained a separate requirement.
- A publication/GC interleaving produced one accepted reference with absent bytes.
  Shared transactional state prevented that counterexample in both modeled orders.

Exact source, results, versions, hashes, limitations and primary citations are
embedded in [technology-review](technology-review.md), with raw copies retained
in the suite project home's `local/architecture-verification/technology/`.
The probe kills processes only at known phase boundaries, not inside commit;
it tests no power loss, WAL, device/fsync failure, PostgreSQL, S3, network,
cryptography, real broker, sandbox or product throughput. Original X1 was inspected
and its artifacts verified, not relabeled a fresh end-to-end execution test.

Current structural verification passes: 30 unique scoped questions; seven
dispositioned findings; eleven failure cases; all review areas; source/decision/
analysis/follow-up links; accepted correction ownership; and unchanged archived
input hashes. Structural checks do not judge the quality or truth of the prose.
Fresh registered checks passed after designated source refresh:

| Check | Observed result |
|---|---|
| Suite contract-library tests | 31 passed |
| Suite hostile immutable-pin tests | 10 passed |
| Suite harness tests | 15 passed |
| Family harness tests | 15 passed |
| Suite packet and family-pin check | Passed |
| Family packet check | Passed, zero errors/warnings |
| Both harness/dossier checks | Passed |
| Extended coverage/archive/adoption check | Passed: 30 questions, 7 findings, 11 failure cases and 12 archived source hashes |
| Contract demo | Structural receipt and unknown-version refusal passed |
| Whitespace checks | Passed in both repositories |

A supplemental artifact/link audit verified 33 protected schema/pin/code/release
files, 16 prior decision bodies, 307 live local links, both unchanged Git HEADs,
and exact probe hashes/embedding. Its first collector falsely treated the app's
supported `file:line` links as missing filenames. The parser was corrected and
all targets passed; no documentation target was broken. Both false positives
and corrected results are retained in `artifact-guard-audit.json` outside Git.

All registered validation commands in this pass succeeded; intentionally unsafe
model outcomes are preserved as counterexample evidence, not erased. Prior
failed checks remain in their original earlier-pass receipts and were not relabeled
as this run. Raw commands/stdout/stderr are retained in each project home's
`local/architecture-verification/registered-checks.json`. EVD-0014/EVD-0025
record this bounded result. Administrative closeout is followed by designated
final refresh/checks recorded outside tracked source in `final-verification.json`,
so that a record does not purport to hash or attest its own later modification.

## Decisions and source corrections

Suite DEC-0008 and packet ADR-008/PLEC-022 are a limited successor to DEC-0006's
incomplete admission/recovery and signing-gate scope. Five suite specification
clarifications define the non-interchangeable invocation classes, retention-linked
deduplication, independent recovery and publication/deletion responsibilities.
Exact wire forms and schema migrations remain separately gated. DEC-0005's full
workflow target and DEC-0007's provisional technology direction are reaffirmed;
all three family decision meanings/gates are reaffirmed without supersession.

No schema bytes, immutable family pin, capability engine, contract-library code,
dependency, license, service, remote repository or production resource was changed.
Earlier uncommitted work was the reviewed baseline, not discarded. Source/routing,
review/task/evidence records, the structural review checker and designated derived
integrity are the authorized local changes. Historical closeout/test records retain
their original scope; new evidence does not rewrite prior results.

## Prioritized remaining work and external decisions

[VP-01..08](follow-up.md) refine the existing SB/FB/packet graph with concrete
owners, dependencies and completion criteria:

1. Before trusting executable planning or published evidence, accept the precise
   bootstrap, horizon, recovery-generation and publication protocols; implement
   their negative cases (VP-01..04).
2. Use the explicit local S2 slice; keep suite transfer trust, family producer
   signing and actual host pilots on their correct tracks (VP-05/06).
3. Qualify real producer imports and compare actual reviewer work against the
   manual and narrower-preview baselines (VP-07).
4. Measure capability-job versus workflow throughput, profile-specific resources,
   artifact copies/egress, restoration scope, packaging and operator labor before
   stable support/SLO/cost commitments (VP-08).

External FQ-012 licensing and OQ-005 retention/residency/hold decisions remain with
the Project Owner/qualified legal reviewers and Product/Privacy/tenant owners.
Actual identity providers, key custodians, production pilots, staffing/budgets and
numeric service commitments need their exact owner facts/evidence. No missing fact
is converted into approval. The bounded verification may close with those concrete
future gates outstanding; it does not authorize broad implementation or deployment.

## Local change accounting

The [verification change inventory](change-inventory.json) distinguishes this
pass's additions/modifications from the 31 suite and 21 family dirty paths that
already existed at entry. Changes remain uncommitted. Exact pre-correction source
snapshots, prior reports and raw experiment/check evidence are retained. No broad
implementation, dependency upgrade, service, publication, deployment or production
change occurred; no remote Git operation or commit was performed.
