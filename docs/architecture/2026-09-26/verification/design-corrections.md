# Corrections selected by independent architecture verification

This is the concrete correction set for suite TASK-0007 and family TASK-0016.
Suite successor DEC-0008 owns adoption; the findings register records closure.
These are design obligations and bounded choices, not implemented controls.
Existing schema/pin bytes remain unchanged. New invocation, retention, recovery
or transfer fields require owner-reviewed versioned contracts before code may
claim those properties. Family signing/stabilization/host/production gates remain.

<a id="VNV-01"></a>
## VNV-01 — Admit planning code before obtaining its plan

Problem: the selected capability is untrusted, but the earlier grant path needs
the plan that its code has yet to produce. A request cannot authorize its own
requested effects. A promise that planning is read-only is not an enforcer.

| Alternative | Benefit | Failure/cost and choice |
|---|---|---|
| Trust an admitted capability's plan command in the application process | Least scheduling/packaging work | Conflicts with the suite's untrusted-capability model; signatures do not confine behavior |
| Have the suite construct every specialist plan | Avoids executing a planner | Transfers domain meaning into the suite; ineligible |
| Separately admit a fixed restricted planning invocation | Breaks the authorization cycle while preserving capability-authored plans | Requires a second invocation class/profile and enforcement tests; selected |

Security/Policy owns a **planning admission** derived from the authenticated
caller and an independently configured policy or explicit local operator choice.
It binds operation (`plan`, or separately permitted dynamic discovery/doctor),
exact artifact/runtime, immutable request/input digests and allowed input mounts,
exact argv, sanitized environment and profile identity (or the digest of that
entire fixed envelope), output channel, resource/time/child-process limits,
tenant/principal and expiry. It is not issued by the
capability and is not an execution approval for its eventual plan. The grant
authorizes only that fixed invocation; the submitted request carries no authority.

Runner/OS enforcement precedes *all* capability code, including dynamic discovery
and plan generation. Static manifest parsing needs bounded trusted parsers; it
does not imply executable discovery. Default planning denies network, credentials,
project commands and arbitrary children; allowed runtime/helpers must be exact,
independently admitted and confined. Input paths never inherit host/home access.
If preparation needs more effects, propose a separate bounded operation and
authority review; the planner cannot expand its own invocation. Missing controls
cause refusal, not an application-user fallback.

The runner produces bounded attributable plan bytes or a planning refusal/failure.
Only after validating and storing that plan can a separate human/policy decision
authorize its requested execution. Cancellation/resource exhaustion can stop plan
generation without authorizing any requested analysis. Direct CLI users obtain
equivalent restrictions from an independently usable local sandbox/host; this
does not make Plectarium mandatory or create a family runtime.

Owner: suite Security/Policy/Runner; capability owns plan semantics. Acceptance:
trace grant issuance to independent confinement to stored plan to later approval;
hostile plan/doctor fixtures attempt undeclared paths, sockets, credentials,
children and output exhaustion; unavailable profiles refuse; a planning grant
cannot be replayed as execution permission. These are future implementation
tests, not passed security claims. Follow-up VP-01.

<a id="VNV-02"></a>
## VNV-02 — Couple idempotency, admission and retention

Problem: after deleting a job/key binding, an old key looks new. The downstream
tool's deduplication window does not solve the suite's own lost identity.

| Alternative | Benefit | Cost/choice |
|---|---|---|
| Keep every result and request forever | Simple lookup | Unbounded retention/privacy assumption; not adopted |
| Purge key bindings and treat absent keys as new | Small metadata | Silently duplicates previously admitted work and loses changed-digest conflicts; ineligible |
| Bound admissible invocation horizons and retain sufficient deduplication state | Finite policy-compatible state with explicit retry semantics | Requires admission expiry/namespace and tombstone contracts; selected |

Jobs and Privacy jointly own the invariant: every invocation accepted for retry,
delayed delivery or offline reconnection must remain resolvable or rejectable
through its entire admitted horizon. Retain approved minimal nonsecret
tenant/operation/key/request-digest, invocation identity/disposition and horizon
state; those hashes/identifiers still require data-class/privacy review. Result
bytes can be purged while the response truthfully says the prior result is
unavailable and **does not schedule it again**. Different digest under the same
admitted key still conflicts.

An old arbitrary key cannot be distinguished from a new one merely by looking at
an empty table. The future admission contract must therefore bind a verifiable
bounded issuance namespace/generation and validity window, or retain sufficient
key state for every still-admissible request. It must not silently assign old
retries a new current namespace. Expired/unknown admission or lost key state
refuses; a new invocation requires an explicit new request/authority rather than
claiming the old one never ran. If policy cannot retain the required binding,
shorten/refuse the corresponding admission horizon or invalidate its namespace
before purge. The change must take effect at every relevant executor, including
still-outstanding/offline grants; changing only the local retention view is
insufficient. If effective invalidation cannot be established, retain the
required binding or refuse the dependent purge/admission until a safe boundary. No numeric legal default or perpetual-retention rule is invented.

Queue/retry/offline windows must fit the chosen horizon; current lease/approval
validity is an additional condition, not a replacement. Human authorization of
a new knowingly ambiguous action does not prove an old effect absent. Recovery
of the deduplication ledger also follows VNV-03. Acceptance: same/conflicting key
after result purge, after control expiry/loss, delayed delivery and namespace
rotation; no duplicate launch from a missing record. Follow-up VP-02.

<a id="VNV-03"></a>
## VNV-03 — Recovery authority must survive or invalidate the restored generation

Problem: restoring epoch 7 after live epoch 8, then incrementing to 8, can make
an old token current. The same backup can lose consumed nonces, key/policy
revocations, trust-version floors and deletion tombstones. An internally
consistent restored database cannot prove its own currentness.

| Alternative | Benefit | Cost/choice |
|---|---|---|
| Increment restored counters and resume | Simple local procedure | Reuses epochs and restores stale facts; rejected by counterexample |
| Independently durable recovery authority/current high-water ledger | Preserves continuity and can reconcile exact prior generations | Separate failure/backup domain and trusted administration; preferred when continuity is required |
| Explicit fresh-generation trust reset | Can recover a local deployment without a hosted service | Invalidates old admission and may require manual re-enrollment/uncertainty handling; selected fallback only with independent operator authority |

Operations owns a recovery coordinator; Security owns accepted generation/trust
transitions; Jobs owns attempts/nonce/dedup state; Privacy owns purge/hold facts.
The recovery anchor must not roll back with the restored control/content backup.
Its concrete implementation is a qualification choice: independently protected
current ledger, or an explicitly authorized new non-reused generation/root and
re-enrollment. Random generation IDs alone are not authority: every relevant
enforcer must admit the reset from a current independent trusted authority and
reject old-generation work. A key restored from the same backup cannot by itself
prove that no later revocation/reset occurred.

Restore starts quarantined with scheduling and ordinary data access disabled.
First reconcile current authority, generation, trust-version floors, revocation,
consumed nonces/dedup horizons, and purge/hold facts against an independent source.
Invalidate old leases/grants/credential paths at the broker, runner and provider
where enforceable. Resolve old live processes and effects independently; a new
generation does not stop them or undo them. A provider unable to revoke a credential
requires an actually established expiry/containment condition, otherwise the
dependent profile remains unavailable. Old offline bundles do not gain validity
under a reset, and unresolved operations remain held for reconciliation.

Current deletion/revocation facts must survive outside the restored generation,
or restored bytes remain quarantined/unavailable until independently reconciled.
A fresh epoch alone does not repair deleted-data resurrection. Historical
inspection requires current data-access authority and honest trust/availability
limits; it does not authorize execution. If no independent anchor or authorized
reset can be established, refuse operational recovery rather than infer freshness
from signatures, timestamps or hashes in the backup.

Acceptance: stale snapshot after later lease, nonce consumption, trust revocation
and purge; repeated/concurrent recovery, missing anchor, unavailable old runner,
expired/unknown clock and lost key. Reject old tokens and keep unrestored facts
unknown; test actual enforcement points before qualification. The deterministic
counterexample only proves that restored-counter increment is insufficient.
Follow-up VP-03; no hosted recovery service is mandatory for local mode.

<a id="VNV-04"></a>
## VNV-04 — Serialize publication with garbage collection and purge

Problem: object bytes can pass verification and be deleted before SQL commits
their accepted reference. Hash addressing and SQL compare-and-set alone do not
serialize a remote object deleter.

| Alternative | Benefit | Cost/choice |
|---|---|---|
| Store all bytes in the control database | One transaction boundary | Large streamed artifacts and backup/queue contention alter the selected operating model; credible for a bounded small-blob profile |
| Age-based GC independent of publication | Simple cleanup | Time delay cannot exclude a paused publisher; ineligible for live references |
| Shared transactional publication reservation and deletion claim, with immutable object generations | Fits selected metadata/content stores without a global distributed transaction | Requires exact metadata states, reconciliation and restricted writers; selected |

Artifact Catalog/Operations jointly own the protocol. Only admitted storage
writers/deleters can mutate managed bytes. Provider bucket lifecycle expiration,
automatic object expiry and independent cleanup must not delete reserved or
referenced managed generations outside the same serialized eligibility protocol.
Disable those mechanisms for managed namespaces unless their conformance is
proved; intentionally configured bypass is not an unavoidable storage fault.
Allocate tenant-qualified staging
objects and immutable locator/version/generation identities. Before verification
and finalization, persist a bounded publication reservation tied to the current
attempt/fence and exact required object set. Verify digest, size, allowed content
and the provider's durability/version observation while that reservation protects
the objects. Finalization atomically checks the still-valid reservation, object
generation and fence, creates the result/reference records and converts protection
to committed references. No capability holds a database transaction while it runs.

GC claims only unreferenced, unreserved eligible generations through a serialized
transaction/CAS on that same metadata. A claimed/deleting/purged generation is
ineligible for publication. Deletion addresses the exact object generation/version;
late deletion must not remove a newly uploaded replacement at a reused locator.
Expired reservations cannot finalize; abandoned uploads can be reclaimed after
the owning attempt/horizon permits it. Storage errors leave explicit unavailable/
quarantine/deleting state, not a verified complete result.

Authorized privacy purge is distinct from orphan GC: first record the current
availability/tombstone decision and deny normal reads/exports for all affected
managed references/projections, then perform resumable exact-generation deletion
and backup policy. New suite grants are blocked at that transition; already issued object URLs,
credentials and in-flight reads have their separately declared revocation/expiry
bounds. Credential expiry proves an access boundary, not deletion. Track new
grant denial, outstanding delegated access, actual byte/backup deletion and
previously exported copies separately. Do not claim completed purge from a
tombstone or expired credential. A profile requiring immediate rechecks needs an
enforceable proxy/equivalent and explicit in-flight behavior. These are lifecycle
obligations, not newly adopted wire enum values. Original content identity and
permitted lineage may remain, but must not claim current availability or complete
retained evidence. Apply
VNV-03 before restoring purged bytes. External exported copies are subject to
their separately owned data policy, not an unsupported global-deletion promise.

Acceptance: enumerate publish-first/delete-first interleavings, crash/expiry on
each side, delayed delete against a replacement, partial upload, wrong tenant,
stale fence, object-provider error and authorized purge during reads. A committed
available result must never be created for absent required bytes; provider/storage
loss after admission is a separate visible availability/recovery event. Model
CAS results are not proof of actual filesystem/S3 durability. Follow-up VP-04.

<a id="VNV-05"></a>
## VNV-05 — Keep suite trust gates distinct from family producer signing

The prior handoff attached family FQ-005 CI/Octon producer-policy pilots to all
suite release/update/approval bootstrap. That introduces an unrelated host gate
and delays standalone suite delivery without establishing its trust properties.

| Option | Consequence | Selection |
|---|---|---|
| One shared signing adoption for all objects | Superficially uniform, but conflates independent owners and unrelated evidence | Reject |
| Unrelated custom crypto in every component | Independence but needless implementation/security burden | Reject as default; standard libraries/formats remain preferred |
| Separate object/owner/adoption tracks with compatible envelopes and shared reviewed primitives where justified | Tests each trust claim without changing producer semantics or inheriting unrelated gates | Select |

| Object or claim | Owner and actual gate | What is not implied |
|---|---|---|
| Suite release/update metadata and trust bootstrap | Suite Distribution/Security; current threat model, verifier/rotation/rollback/offline tests and exact adoption | No Octon runtime or producer-wide signing-policy prerequisite |
| Suite approval/lease and execution-transfer capsule | Suite Policy/Runner/Security; accepted transfer contract before implementation, exact authority/replay/clock/expiry/recovery tests | A capsule signature is an issuer's assertion, not proof the producer signed its inner result |
| Suite evidence export/consumer verification assessment | Suite consumer/data owner; export rights, admitted signer role, original bytes and qualified verification | Does not add or rewrite a native producer signature or grant execution |
| Capability-native result signatures/shared family policy | Capability owner and Family Security/Provenance; FQ-005's threat model and real CI/Octon result-flow evidence before shared-policy adoption | Suite-specific trust qualification does not satisfy this family gate |
| An actual Octon provider/integration | Octon and capability owners; FQ-010 pilots for the claimed interface | Not required for an independent local non-Octon use case |

Mandatory family semantics remain consumed through exact pins. A suite can sign
its own wrapper over an unchanged native result and explicitly describe only its
own assertion. It cannot fork an inner schema or misattribute producer authenticity.
Standard compatible cryptographic primitives do not merge these authority roles.
OQ-004 and OQ-007 remain Proposed pending their exact suite reviews/contracts;
FQ-005 and FQ-010 retain all original evidence gates. Follow-up VP-05.

<a id="VNV-06"></a>
## VNV-06 — Make the local S2 dependency slice executable

Choose a local proof slice over building every server/remote/trust adapter before
the first complete path. The latter is eligible as a development sequence but
has more independent dependencies without improving proof of the local path.
The following are **all required** for the local S2 checkpoint, in order; none
can be waived merely because a dependency is called “as applicable.”

| Step | Required dependency and exit evidence |
|---|---|
| L0 — Exact candidate | Existing S0/FND-002 plus a real capability distribution/native profile and frozen scenario; reviewed local artifact admission, explicit dependencies and no public support claim |
| L1 — Admission and authority | S1 security/catalog/identity/policy contracts; local OS principal/tenant, explicit approval rights, VNV-01 planning admission and independently enforced local profiles; unsupported controls refuse |
| L2 — Durable control and data | Local SQLite/filesystem implementation of job/attempt/outbox/result/compatibility contracts; VNV-02 dedup retention, VNV-03 local recovery boundary and VNV-04 publication/deletion rules |
| L3 — Actual invocation | One actual qualified/admitted local runner/capability profile, exact inputs/permissions and serialized contracts; real isolation/expiry/cancellation/limit checks, not mocks bypassing security boundaries |
| L4 — Evidence and parity | Real native result ingestion/inspection and standalone result export; paired direct/suite comparison, separate job/completion/availability, missing/denied/partial/corrupt cases |
| L5 — Adverse checkpoint | PLEC-MCA-001/002 traces with crash/duplicate/stale fence, revoked/expired start, effect/report uncertainty, upload/purge/recovery cases within the offered profile; independent review |

The accepted S1 graph is unchanged; its semantic contracts/negative fixtures
precede S2, while adapters for unoffered modes are not falsely claimed implemented.
S2 native result export is evidence portability, not an offline execution-approval
transfer protocol. Local development artifact admission can bind inspected exact
bytes under explicit operator policy; it is not a published-release trust claim.

Separate subsequent branches: server PostgreSQL/object-provider and multi-tenant
qualification; organizational OIDC; hosted/private runner identities and isolation;
suite-owned signed release/update and execution-transfer adoption; customer-controlled
and air-gapped deployment exercises; public naming/BOM and S4/S5 release gates.
No branch is dropped. All five mature-v1 modes remain mandatory before the mature
support claim. FQ-005/010 host pilots gate their own claimed integrations, not L0–L5.
Follow-up VP-06 ties these explicit exits to the existing packet tasks.

<a id="VNV-07"></a>
## VNV-07 — Compare the nearest workflow alternative and test the benefit

| Candidate | User value and cost | Decision |
|---|---|---|
| Titra → Ortha bounded conformance preview | Tests-to-requirements traceability with two specialists and fewer import edges; does not supply independent code-audit evidence | Credible earlier preview for a narrower explicitly chosen user scope |
| Verity/Titra → Ortha selected source-change review | Adds code observations to behavioral evidence and declared requirement assessment; more integration/qualification and potential duplicated evidence | Retain as the selected complete target when all three evidence scopes are requested |
| Manual direct CLI workflow | Independent, transparent, low suite infrastructure | Retain as baseline/fallback and the comparison arm; suite must demonstrate coordination value |

The first-three family sequence supports contract learning but does not prove
user benefit. A two-specialist preview must not be described as a qualified
three-domain review. Verity may be shown independently until its exact Ortha
import is owner-qualified; no fabricated namespace or silent evidence edge.
No capability is mandatory for a narrower operation merely to satisfy a template.

Product/Evaluation should freeze paired complete, partial, conflicting and
wrong-subject cases with equivalent effective inputs/permissions. Compare manual
CLI and suite review: can the reviewer correctly identify source, checked scope,
limitations, authority and next evidence need? Count manual artifact discovery,
cross-tool copying/identity reconciliation and task time; vary presentation order
to reduce learning effects. A minimal engineering pass requires correct answers
for all fixed cases, no manual identity copying/reconciliation in the suite path,
and strictly fewer median coordination steps than the manual baseline without
hiding any gap. If it fails, revise the workflow or product-value claim before
expanding. Time improvement and broader user benefit require a real pilot, not
agent agreement or the structural checker. This is a falsifiable test design,
not an executed usability study. Follow-up VP-07; A01 target is reaffirmed.

## Qualification clarifications retained without new findings

Connected profiles must specify actual start-admission ordering, revocation
observation/acknowledgment bounds, credential/lease expiry and partition refusal.
Delayed starts after effective expiry refuse. Existing processes need actual
containment and independent effect reconciliation; human permission cannot prove
an unobserved effect absent. Offline profiles cannot know later remote revocation:
admitted snapshot/window and trusted-clock/recovery requirements must be explicit;
missing/expired/unknown prerequisites refuse the dependent execution, while
historical inspection still requires current data-access authority.

Workload units are capability jobs/attempts, not whole workflows. Three 60-second
capability jobs consume about 180 slot-seconds/workflow even if some run in
parallel. With 100 fungible slots the ideal ceiling is about 0.56 workflows/s;
at 60% occupancy the illustrative target is about 0.33/s, not 1 workflow/s.
These are arithmetic estimates, not measurements. Real capability/resource/runner
pools are not necessarily fungible, retries and planning consume capacity, and
human holds do not occupy execution slots. Qualify each pool's service-time
distribution and admission/backpressure; keep average duty-cycle cost separate
from peak/sustained load. Staffing and customer budgets remain unprovided facts.

Python, mode-specific databases, OIDC, VM isolation and the update direction remain
provisional/proposed at their existing gates. The review does not justify building
competing control planes or claiming those choices optimal for unmeasured loads.

The deployment staffing roster, operator expertise and maintenance budget are
unknown. A “small team” is an assumption to test, not an observed fact. Before
public runtime/packaging stabilization, compare the chosen Python package with
a minimal Go (or justified TypeScript) packaging/contract-vector probe on the
actual target platforms, even if preliminary Python latency is adequate; do not
build competing products. Also compare the selected VM tier with a userspace-
kernel sandbox where the same explicit threat/control criteria can be met.
Existing prototype code volume, compiler target lists and generic sandbox claims
do not settle total maintenance, portability or actual containment. VP-08 owns
these bounded discriminators and the workflow-versus-job load-unit definition.
