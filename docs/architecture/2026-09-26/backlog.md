# Suite implementation and qualification handoff

> **Independent verification update:** read this design with
> [DEC-0008 corrections](verification/design-corrections.md) and the
> [prioritized verification handoff](verification/follow-up.md). Original
> pre-correction bytes are preserved in verification/history. Design adoption
> remains separate from implementation and qualification.

These packages refine the accepted S0–S5 dependency graph. They are planned work,
not authorization to implement, run external effects or release. Current S0 and
the bounded contract library are complete; remaining S1 behavior is not.
DEC-0005..0007 and the question register route the precise design dispositions.
The detailed WF/T experiment lists in the option analyses are acceptance detail
for these packages, not competing schedules.

<a id="SB-01"></a>
## SB-01 — Freeze scenario and compatibility inputs

Owner: suite Architecture/Product with producer/consumer maintainers. Depends on
this pass's reviewed design. Pin SC1 direct and SC2 change-review fixtures, native
producer formats and exact distribution/schema/profile identities. Obtain the
Ortha-owned decision needed for any legacy Verity import, or display that result
independently and exclude it from conformance inputs. Do not infer namespaces or
substitute Sibyl's import policy. Specify semantic parity assertions and permitted
operational differences. Complete when exact input/permission/environment matrices,
failure cases and owner-reviewed qualified transformations are reproducible.
This unblocks PLEC-CAT-001/ART-001/BOM-001 design; it does not declare support.

<a id="SB-02"></a>
## SB-02 — Security, identity and plan enforcement foundations

Owners: suite Security/Identity/Runner; depends on S0/FND-002 and SB-01 threat cases.
Continue PLEC-SEC-001 and CAT-001, then IAM-001/POL-001 in their accepted graph.
Implement local OS identity/tenant and configured OIDC identity ports, deterministic
deny/subset policy, exact plan/approval binding and independent approval rights.
Trace enforcement from API through store/broker/runner/capability/tool/OS/provider.
Complete when wrong issuer/audience/tenant, stale policy, self-approval rules,
credential replay, known secret leakage through raw/native results into catalog,
logs/index/export/backup, child/egress/path/resource escape and adversarial profile cases
fail at the correct boundary. Security review must name residual privileged-host
trust; a valid plan or rootless container alone is insufficient. Concrete enterprise
IdP procurement/enrollment needs operator requirements and authority separately.

<a id="SB-03"></a>
## SB-03 — Job, attempt and uncertain-effect contract

Owners: suite Jobs/Policy/Runner; depends on SB-02 and existing PLEC-JOB/RUN sequence.
First accept the reviewed versioned representation of uncertain effect outcome,
reconciliation evidence and retry eligibility; current wire enums are unchanged.
Any accepted lifecycle meaning change requires a successor ADR and migrations.
Implement atomic state/outbox, immutable attempts, monotonic epochs/fences,
tenant+operation idempotency and compare-and-set finalization. A stable downstream
logical-operation key persists across attempts only where the tool guarantees it.
Complete with crash-before/after-commit, lost ACK, effect-before-report, authoritative
absence versus ambiguous query, duplicate delivery, stale process/fence, cancellation,
partial upload and restore tests. Unknown effects remain held for reconciliation;
no automatic retry, no implicit rollback or exactly-once claim.

<a id="SB-04"></a>
## SB-04 — Signing and offline transfer adoption

Owners: suite Security/Provenance/Distribution for suite-owned objects; family
FB-05/domain owners separately own producer-result policy.
Depends on scenario/trust analysis; implementation waits for the accepted transfer
contract as OQ-007 requires. Specify object/tenant signer roles, trust roots and
custody, algorithms/formats, credential windows, clock/epoch/replay rules, rotation,
revocation, lost-key/ledger recovery and offline limits. Apply the VNV-05
object/owner/gate table: suite-owned update/approval/transfer follows its own
review; FQ-005 real CI/Octon applies to shared producer signing and FQ-010 to
actual host claims. Neither is an unrelated local bootstrap prerequisite, and
no suite object may fork or forge inner family signed bytes. Complete with Security/Provenance acceptance of the exact
profile and contract fixtures/migrations. Then prove signed offline distribution,
approval/execution/result export-import, wrong roots/roles, replay, downgrade,
incomplete packages and recovery without resurrection of authority.

<a id="SB-05"></a>
## SB-05 — State, work delivery and artifact adapters

Owner: suite Architecture/Operations; depends on SB-01..03 semantics and A10 envelope.
Implement Python application ports, patched/pinned SQLite/local filesystem and
PostgreSQL/leased database work plus S3-shaped object adapter for server mode.
Choose exact versions only after dependency and platform review. The ambient
SQLite used in X1 is not a WAL-qualified build; verify the documented fix.
The local adapter subset is the S2 L2 dependency; server/remote adapters are
later branches and must pass the same contract tests before their mode is offered.
VNV-04 publication reservations/deletion claims and VNV-03 independent recovery
authority are required in each actual adapter. Run equivalent transaction/fence/recovery tests across stores; test local power-loss,
fsync/atomic installation, partial objects, provider conditional writes, tenant
side channels, starvation/poison work and migration rollback. Complete when
streaming memory is bounded independently of artifact size, exact provider behavior
passes and acknowledged metadata/byte durability is characterized. A separate broker
requires measured contention/fanout/ownership need and its own decision.

<a id="SB-06"></a>
## SB-06 — Minimum complete S2 control-plane checkpoint

Owner: suite Architecture/Evaluation with one capability maintainer; depends on all
remaining S1 semantic contracts and the exact L0-L5 local slice in
verification/design-corrections.md#VNV-06, mapped by VP-06. Server/provider/OIDC
and full execution-transfer implementations are later branches; no local
requirement is waived with an undefined applicability exception. Candidate priority is Verity,
following the roadmap; admission requires an actual qualified distribution and
compatible profile. Prove exact discover → request → capability plan → approval →
queue/lease → execution → durable result → truthful inspection. Paired direct use
must work with suite absent and account/network denied for offline operations.
Complete PLEC-MCA-001/002 positive and adverse traces, install/doctor/export tests
and independent review. This is a checkpoint, not S3 completion or a supported BOM.

<a id="SB-07"></a>
## SB-07 — Cohesive change-review experience

Owners: suite Interfaces/Product and Verity/Titra/Ortha maintainers; depends on
SB-06 and qualified actual producer/consumer implementations from SB-01.
Build CLI/API and web projections over the same services, then SC2. Reviewers
must trace native findings/claims/conformance to exact subject, requirement,
tool/config/environment and evidence identities; distinguish genuine conflicts
from different scopes/questions. Further evidence is a proposed authorized request.
Completion: paired semantic assertions and observed user task completion/effort,
accessible partial/unknown/denied diagnostics, no hidden actions. Measure useful
reviewer effort before expanding scope. Sibyl is a later owner-qualified extension.

<a id="SB-08"></a>
## SB-08 — Deployment, packaging and recovery matrix

Owners: suite Distribution/Operations/Security; depends on SB-04..07 and every
offered profile. Qualify local, hosted, private-runner, customer-controlled and
air-gapped modes as required by S3/S5. Begin candidate platforms with Linux
x86-64/arm64 servers and macOS arm64/Linux local clients; no Windows/native or
capability-platform claim without evidence. Exact support remains an owner decision.
Complete clean-host/offline dependency closure, no-account installation, explicit
update/rollback, separate data/key purge, export to another machine, credential
expiry, interrupted upgrade, key loss, network partition and restored-epoch tests.
Publish support only after all applicable gates; unsupported profiles refuse safely.

<a id="SB-09"></a>
## SB-09 — Workload, service budgets and privacy decisions

Owners: suite Product/Operations, Privacy/Legal and tenant data owners; scenario
measurement depends on SB-06..08, owner/customer intake can begin earlier.
Test the stated S2/server envelopes at 0.1×/1×/10× and skewed tenants; record
hardware, versions, p50/p95/p99, errors, queue age, bytes, memory, resource and
operating-cost assumptions. The proposed latency, 99.5% budgeting point and
recovery numbers are targets, not current behavior or promises. Select final SLI
definitions, SLO/RPO/RTO and staffing/cost budget only after measured failure and
restore exercises and Product/Operations acceptance. Compare stronger availability
against real customer benefit and total operational cost.

Separately obtain the exact approved policy matrix for control/events/results/raw
logs/caches/audit/exports/backups/quarantine: duration, residency, deletion rights,
hold source/review, backups and restoration. Product/Privacy/qualified Legal and
tenant owners must decide it. Sensitive/organizational pilots require configured
policy first. Complete resumable purge/hold and no-resurrection restore tests under
GATE-PRIVACY; do not invent legal retention from the 30-day cost example.

<a id="SB-10"></a>
## SB-10 — Public names and supported mature release

Owners: suite Product/Interface/Distribution/Release with capability maintainers.
Public-name review can start independently; exact artifact support depends on
SB-01..09 and retained S4/S5 gates. Preferred eventual suite binary is `plectarium`;
verify required registry namespaces/ownership, normalized collisions, PATH routing,
help/install/upgrade/uninstall and migration before adoption. Dated registry 404s
are not reservation, ownership or trademark evidence. No publication occurs here.

Build an exact immutable BOM only from qualified distributions, operations,
platforms, contracts/profiles, permissions and supported modes, with standalone/
suite parity, migrations, fresh evidence, owner review and explicit limitations.
Current supported set remains empty/unassessed. Reproducible distributions, SBOM,
provenance, signing, operational/security/privacy/accessibility and all required
release gates must pass before mature-v1 admission. Family licensing/signing and
provider/customer commitments remain separately owned. Release/publication needs
separate current authority even after every technical gate passes.

The [verification follow-up](verification/follow-up.md) refines SB-02/03/04/05/06/07/09
with VP-01..08, including exact bootstrap admission, deduplication horizons,
non-resurrection recovery, GC/publication and matched workflow/runtime comparisons.
These are refinements of this task graph, not a second implementation program.
