# Independent workflow systems review

Date: 2026-09-26. Reviewer: fresh `vnv_workflow` subagent, independent of the
authors of the reviewed architecture. Scope: the end-to-end workflow and its
authority, evidence, independence, failure, and recovery boundaries. This is a
design review, not an implementation or security qualification.

## Evidence basis and limits

I read the suite and family repository instructions, current governance, suite
DEC-0005–0007, family DEC-0007–0009, the target architecture, baseline, workflow
options, relevant technology/security/recovery sections, question register and
backlog. I checked the controlling suite lifecycle, approval, runner, identity,
catalog, artifact, retention and security specifications and the family
invariants, interface, planning, authority, evidence, import and completion
rules. Before inspecting the relevant capability contracts, I read current
Verity, Titra and Ortha instructions and governance. Their charters, planning,
execution, subject and import rules supply the domain boundary evidence below.

The checkout is the preserved, uncommitted architecture work over suite HEAD
`47181c370ebfd4fcd47177f169d192910c49fd32`. Existing modified/untracked governance,
packet and architecture files were observed and were not changed by this
reviewer. References below identify the inspected pre-correction text; later
coordinator corrections require a separate closure observation.

The workspace container has no `AGENTS.md`; the suite and sibling repository
roots do. No closer instructions were found under the reviewed suite docs.
No previous report, validator result, fixture label or test name was accepted
as proof of runtime behavior. No product code, broad test suite, external
service, dependency installation or publication was run. The counterexamples
are small state traces derived from the written contracts; they are not
reported as executed fault-injection tests. No external research was needed
to establish these protocol gaps.

## Minimum responsibilities reconstructed from the intended outcome

The useful end state is a maintainer inspecting attributable evidence about one
exact source change and deciding what to do next. Independent capabilities
must still install, plan, run, inspect and export their own useful results when
the suite is removed. Narrow composition must carry immutable evidence and
typed consumer interpretation without creating shared domain authority.

This entails the following minimum obligations, regardless of technology:

1. A caller can identify and obtain exact distributions and their dependency
   closure without executing untrusted discovery metadata or depending on a
   live registry, hosted account or AI service.
2. An admitted invocation binds the actor, tenant, exact input bytes and scope,
   executable identity, effective environment, operation, resource bounds and
   authority. Every invocation of untrusted executable code, including plan
   generation, has an independent enforcer.
3. A specialist can describe work before that work is authorized. Approval
   binds exactly the resulting plan; changed material inputs or effects require
   review. The suite coordinates explicit steps and does not invent domain work.
4. Leases, delivery and retries preserve one logical invocation's identity.
   Control-state acceptance does not prove external effect completion or
   process death. Unknown effects remain unknown until sufficient evidence.
5. Results preserve native meaning, completion, provenance, limitations and
   admissible bytes. Integrity, authenticity, applicability, availability,
   freshness, compatibility and domain conclusion remain distinct.
6. A consumer owns mappings and derived conclusions; a human or external
   process owns downstream action. Export and retained verification assets
   keep the evidence understandable independently of the suite.
7. Operations can upgrade, restore, withdraw support, purge and recover without
   recreating authority, concealing lost evidence or reopening a supposedly
   deduplicated invocation. Promises must fit the actual retained state and
   available clock/revocation knowledge.

These obligations fit the independent-product and optional-suite direction.
They do not require a universal runtime, universal domain schema, mandatory
registry, common implementation language, autonomous planner or suite verdict.

## Findings

### VW-01 — P1 — Plan generation has no complete pre-approval enforcement path

**Classification:** genuine design gap; implementation is not merely absent.

**Requirement and locations:** suite
`plectarium-product-build-packet-v1/spec/request-plan-and-approval.md:5–15`
says a request carries no execution authority and the selected capability
produces the canonical plan.
`docs/architecture/2026-09-26/workflow-options.md:91–94` moves from static
discovery to that plan and then to approved runner execution.
`docs/architecture/2026-09-26/technology-options.md:69–76` makes the
scheduler/runner grant plan-bound and requires isolation before capability
invocation, but does not define a separately admitted invocation that can
generate the first plan. Suite Security Constitution lines 7–9 and 13–17
expressly include untrusted capabilities and runner boundaries.

**Existing rule checked:** A07 lines 64–67 and 75 correctly reject capability
self-checks as the sole sandbox, including in standalone use. Titra
`titra-verification-assurance-build-packet-v1/spec/verification-plan.md:14–15`
forbids project execution, network and credential acquisition during planning;
Ortha `ortha-specification-conformance-build-packet-v1/spec/request-plan-and-permissions.md:17–18`
similarly requires read-only planning without hidden retrieval/authentication.
These describe cooperative capability behavior. They do not supply the missing
suite admission/enforcement state. Verity's
`verity-codebase-intelligence-build-packet-v1/spec/execution-security.md:10`
explicitly treats its engine as trusted; that narrower assumption cannot close
the suite's untrusted-capability case.

**Counterexample:** an authorized submitter provides frozen inputs and selects
an exact catalog artifact. To obtain its plan, the application invokes that
artifact's `plan` operation. Its code attempts an undeclared file read, network
connection, child process or unbounded output before returning a plausible
plan. No canonical plan/approval yet exists, so the specified plan-bound lease
cannot be the authority for this invocation. Executing it as the application
user violates the independent-enforcer requirement; refusing every such
invocation prevents the stated lifecycle from reaching approval. A digest and
signature identify the code but do not constrain it.

**Consequence:** implementations must invent an undocumented execution grant
at the first trust boundary, or rely on the very component declared untrusted.
This affects even an offline, read-only first capability path and is not
deferred by postponing controlled-resource execution.

**Minimal correction:** suite Security/Policy/Runner owners should define a
separate fixed planning invocation/envelope before the capability-authored
execution plan. It must derive authority from the caller/policy, bind the exact
artifact and immutable allowed input mounts, enforce bounded output/resource/
process/filesystem access independently, deny network/credentials/project
execution by default, and yield an immutable attributable plan or refusal. It
does not authorize any work requested by that plan. Discovery/doctor CLI
confirmation must use an equivalently explicit boundary. A capability needing
material preparation must obtain a separately reviewed bounded preparation
operation; it cannot make the planning envelope broader by requesting it.
Record this in the A03/A07/SB-02/SB-06 design and owning decision process without
silently changing existing wire schemas or introducing a shared family engine.

**Closure criterion:** a reviewed trace covers request admission through
planning lease/invocation, isolation, cancellation, bounded plan output and
later approval. A hostile plan/doctor executable cannot access undeclared
paths, sockets, credentials, descendants or resource budgets; a platform
without the required planning profile refuses. Both direct and suite paths
remain usable, and no planning grant is reusable as execution approval.
Written responsibility closure is distinct from these later implementation
tests.

### VW-02 — P2 — Suite deduplication lifetime is not coupled to purge and request admission

**Classification:** genuine design gap at the Jobs/Retention boundary.

**Requirement and locations:** suite
`plectarium-product-build-packet-v1/spec/failure-recovery-and-idempotency.md:5–7`
promises that an identical tenant/operation key and request returns the existing
result, and a different request digest conflicts.
`docs/architecture/2026-09-26/technology-options.md:153–160` retains that
unqualified logical binding. In contrast,
`plectarium-product-build-packet-v1/spec/scheduling-quotas-and-retention.md:20–28`
and technology options lines 577–591 permit policy-driven control-metadata
purge with only an allowed minimum tombstone. Neither the key promise nor
SB-03/SB-09 specifies the deduplication identity that must survive, or the
admission horizon after which an old key must be refused.

**Existing rule checked:** technology options lines 172–175 explicitly require
the downstream tool's durable key, retention window and query semantics to be
verified. That correctly bounds receiver-side deduplication; it does not define
the suite's own key ledger. Restore-specific monotonic/replay-state issues are
being reviewed separately and are not duplicated here.

**Counterexample:** (1) request `K` with canonical digest `D` is admitted and
completes; (2) authorized retention removes its job/request key binding while
leaving a minimal audit record that cannot resolve `K`; (3) delayed delivery,
client retry or reconnection submits `K,D` again. Lookup now finds no record
and admits a second job instead of the promised prior invocation. Likewise,
`K,D2` can cease to be recognized as a conflict. A presently valid automatic
policy can authorize the duplicate plan, so plan review alone does not restore
the original single-invocation intent. Result-byte purge is harmless to
deduplication only if a sufficient control tombstone remains.

**Consequence:** configured retention can silently weaken an accepted retry
contract, duplicate approved work and lose changed-request conflict detection.
The issue exists without any database rollback and cannot be fixed solely by
checking a downstream tool's idempotency window.

**Minimal correction:** Jobs/Policy and Privacy/Retention owners should adopt
one invariant linking accepted submission/retry/offline validity horizons to
the suite's nonsecret deduplication state. Preserve enough tenant/operation/
key/request-digest and invocation disposition to resolve or refuse duplicates
through the full admitted horizon. If retention or state loss makes this
impossible, reject old/ambiguous invocations or require an explicitly new
invocation and authority; do not treat absence as proof that the old request
never ran. Define truthful `result purged/unavailable` responses separately
from permission to rerun. No universal numerical/legal retention period or
forever-retention default is necessary.

**Closure criterion:** the design identifies key lifetime, scope, permitted
tombstone, privacy constraints, horizon enforcement and owner. Acceptance cases
include identical and conflicting keys after result purge, control-metadata
expiry, delayed queue/client/private-runner delivery, and renewed explicit
invocations. No duplicate work starts merely because earlier bytes were purged.

## Boundary trace

All rows are architectural obligations, not assertions that controls currently
exist. “Covered” means a rule and responsible layer already exist, with their
stated implementation/profile gates still open.

| Boundary | Owner and authoritative state | Enforcer and safe downstream assumption | Failure and recovery; review result |
|---|---|---|---|
| Distribution → installation | Capability/distribution owner; exact artifact, dependency closure and release/trust coordinates | Explicit operator installation, admitted verifier/root and platform controls; presence is not execution authority | Missing/corrupt/incompatible dependency gives diagnosis or refusal, no hidden install. Covered by workflow A02 and family DEC-0008; clean-host qualification remains open. |
| Installation → discovery | Capability owns static manifest; suite owns assessed catalog/BOM | Bounded static parser validates bytes/identity/media/limits without invoking product code; catalog is a support assertion, not domain truth | Substitution, unknown version or absent artifact is quarantined/unassessed. Explicit CLI confirmation still needs the VW-01 boundary. |
| Caller → identity and immutable subject | Human supplies intent and corpus/authority; identity service and producer own their respective identities | Suite authenticates principal/tenant; capability computes native subject/scope; mount/snapshot and digest checks bind actual input | Wrong tenant, changed dirty overlay/configuration or unknown material dimension fails or narrows truthfully. Covered by request spec and workflow A04. |
| Request → capability plan | Capability owns plan semantics; suite must own invocation authority and plan storage | No sufficient pre-plan grant/enforcer path is specified; read-only promise alone is insufficient for untrusted code | VW-01. Never run plan code with ambient application authority to repair the gap. |
| Plan → approval | Human/external policy decides exact plan and narrowed permissions; immutable decision record | Separate approver rights, tenant/action/resource checks, current policy and exact plan digest | Denial/expiry/mismatch returns to review; no fabricated capability result. Covered by approval spec and A03/OQ-002. |
| Approval → scheduling/start | Jobs/Policy/Runner own exact bindings, current attempt/fence, validity and lease | Service revalidates at schedule/lease; runner refuses mismatched/expired/revoked lease; independent broker checks scope/TTL/current lease | Revocation/expiry cannot be repaired from a cached signature. Live start/revocation race, bounded propagation and disconnected validity must be defined in offered profiles and tested. Covered requirement and open SB-02/SB-04/SB-08 qualification. |
| Runner → capability/tools | Capability owns operation semantics; runner/OS/provider own confinement | Immutable mounts, exact code and argv, no ambient secrets, child/resource/egress bounds, provider-side narrowed credential | A lying capability is contained by independent enforcement; compromised privileged runner/host is a declared residual threat with revocation/quarantine response. Covered by A07; no tested hostile-workload profile established here. |
| Tool execution → outcome/report | Capability records native evidence; Jobs/Runner reconcile attempts; external tool owns effect receipt/dedup guarantee | Control ACK, fence and successful upload cannot establish zero/one external effects | Effect before lost ACK holds for authoritative receipt/absence or scoped reconciliation; no blind replay/automatic compensation. Covered by A08. |
| Attempt → control finalization | Jobs own transaction/outbox/attempt/fence/CAS; native capability completion is separate | Current attempt alone can finalize; duplicate delivery can rediscover prior logical invocation only while its identity survives | Stale uploads stay quarantined; surviving process is not declared dead. Covered by A08; suite ledger lifetime is VW-02. |
| Native output → artifact/result | Producer owns native identity and redaction; suite owns bounded admission, verification, tenant references and lineage | Independent bounded admission checks integrity, binding, content safety and supported profiles before normal storage/export; signature is not semantic correctness | Malicious archives, corrupt/partial bytes, unsupported schemas and known secrets fail normal admission. Sanitized successor gets a new identity. Covered by A07/A02; artifact durability/GC races are a separate review. |
| Upstream result → consuming capability | Consumer owns versioned compatibility/applicability transform and derived conclusion | Exact native subject, completion, provenance, class, scope, freshness and limitations remain attributable | Missing/stale/partial/conflicting/mismatched inputs cannot become satisfaction by omission. Ortha's Verity edge specifically requires its own reviewed legacy profile. Covered by workflow A04 and Ortha import contract. |
| Results → display/export | Suite owns projection and tenant authorization; capability owns native inspection semantics | Escape hostile content, preserve separate truth dimensions and permissible verification assets; availability is not inferred from digest | Export rechecks authorization/admissibility; purged raw bytes display unavailable; local bundle can survive suite upload failure. Covered by A02/A07/OQ-005. |
| Evidence → downstream decision | Maintainer/CI/harness owns supplied project policy and subsequent action authority | Neither a conclusion, complete job, UI action suggestion nor valid signature is permission | Gaps propose new scoped requests; merge/release/communication still need their own decision. Covered by family INV-005/017 and workflow A03. |

## Removal tests

| Removed component | What must remain useful | Justified degradation and evidence |
|---|---|---|
| Plectarium suite | Each capability's explicit install, canonical CLI/CI plan/run, native inspect/verify/export, diagnostics and independent sandbox | Loss of suite catalog, queue, unified UI and suite metadata is legitimate. Native semantics cannot disappear. Family INV-001/004/013, target lines 80–88 and A02 state this; no current release was qualified by this review. VW-01 must be closed without mandating the suite as standalone sandbox. |
| Hosted account, provider or AI | Fully provisioned offline core and local identity remain usable | A requested provider-specific operation may refuse or report missing coverage. It cannot silently install, fetch, change mechanisms or claim the same coverage. Family invariants and A02/A09 cover this distinction. |
| Registry or network | An explicitly provisioned exact distribution, schema, tool and trust bundle can be inspected/run offline within its valid profile | New artifact acquisition, renewal or latest revocation knowledge may be unavailable. No `latest` lookup or hidden bootstrap can substitute. Static discovery and OQ-007 cover this; expiry can correctly prevent new execution. |
| Another specialist | Verity's own audit, Titra's explicitly supplied claim verification and Ortha's native conformance/mapping work remain independent products | SC2 cannot claim its complete composed evidence set if a required producer is absent. The remaining products must expose missing upstream evidence and retain any useful bounded native work. Ortha must not recreate Titra or infer missing verification; Sibyl is not required to perform SC2. The charters/import rules and workflow SC2 cover this. |

## Adversarial cases and classification

| Challenge | Review result and reason |
|---|---|
| External effect occurs before ACK/report | **Covered with existing rule.** A08 distinguishes effect outcome from control state; stable receiver key or authoritative receipt/absence is required. No claim of generic exactly-once effect exists. |
| Duplicate delivery, retries and idempotency retention | **Covered in part; genuine gap VW-02.** Control CAS and receiver key windows are explicit; suite key-state retention and admission lifetime are not coupled. |
| Approval/key/policy revoked between planning and start | **Covered with existing rule, profile qualification open.** Approval spec lines 41–44 and runner spec lines 17–19 require revalidation/refusal; A07 broker rechecks lease/scope/TTL. Qualification must demonstrate the actual start/revocation race and declared visibility window. No immediate global-revocation promise is inferred for disconnected runners. |
| Lease expires while child process survives | **Covered with existing rule.** A08 and SC3 forbid inferring death from lease expiry, require containment/reconciliation, quarantine stale upload and restrict retries. Killing a process is not proof of no prior effect. |
| Capability, runner or tool lies | **Covered for execution; VW-01 for planning.** Capability/tool self-report is not enforcement or authenticity. Independent OS/provider controls and residual privileged-host trust are explicit. Result integrity/subject checks cannot make a malicious runner's invented observation true; no stronger assurance is established. |
| Subject/configuration/environment mismatch | **Covered with existing rule.** A04 and SC2 bind material dimensions and require a new plan/evaluation. Consumer-owned mapping prevents a narrow workload from satisfying a broader obligation. |
| Stale, partial, conflicting, missing or incompatible evidence | **Covered with existing rule.** A04 and family/Ortha import/completion contracts preserve the dimensions; no timestamp refresh, empty-field wildcard, consensus or omission-based pass is allowed. |
| Malicious or secret-bearing bundle | **Covered with existing rule.** Bounded isolated admission, archive/path/size controls, secret rejection before normal persistence, separate authorized incident custody and attributable sanitized identity are explicit. This does not prove perfect secret detection. |
| Independently upgraded capability or schema | **Covered with existing rule.** Exact qualified profiles, locked jobs, new BOM/transform and retained historical readers are explicit. An identically shaped or signed schema does not establish semantic compatibility. |
| Restore and old runner/ledger state | **Separate technology review.** Existing design requires monotonic state, revoked old authority and reconciliation; independent recoverability/high-water and storage races are not closed by this workflow report. |
| Offline clock rollback or unavailable current revocation | **Covered with existing rule, gated profile unresolved.** OQ-007 lines 728–743 fails new execution closed on missing/expired trust or ledger while retaining qualified historical inspection. Accepted snapshots and validity windows cannot prove latest revocation; SB-04 must make the particular clock/trust policy concrete before implementation. |

## Revocation, delayed starts and reconciliation by mode

The specifications do not promise instantaneous knowledge of revocation at
every disconnected executor. Therefore this review does not invent that promise
and then report its impossibility as a defect. It also does not treat the phrase
“reject revoked leases” as a complete implemented revocation protocol.

| Mode or transition | Required interpretation and remaining qualification |
|---|---|
| Local suite or standalone executor with local authority | Read current local policy/approval state at the admitted start boundary and enforce all effective deadlines. A plan produced yesterday does not itself authorize a start today. Local OS identity does not remove review, expiry or resource limits. |
| Hosted control plane and connected runner | Scheduler/lease issuance revalidation and independent broker checks are assigned. Before support, the offered profile must name the start-admission ordering point relative to revocation, the maximum accepted observation/acknowledgment delay, lease/credential validity intersection and action on a lost revocation channel. A valid cached signature is insufficient evidence of current authority. |
| Private runner or customer-controlled deployment during partition | Connected semantics apply while the relevant authority is reachable. Partition does not silently convert a connected grant into an offline one. Only a separately admitted bounded disconnected profile can permit continued/start work; otherwise deny a fresh start when current validity cannot be established and contain/reconcile existing work according to the profile. |
| Intentionally air-gapped execution | The accepted snapshot, local authority, exact transfer/nonce identity and validity window determine what can be known. Later remote revocation cannot be known before admitted updated media arrives. The profile must expose that bound rather than report globally current trust. Unknown/rolled-back time, expired snapshot or missing replay state blocks new execution; historical inspection stays available with limits. |
| Approval/lease/credential expires before delayed process start | Admission must refuse using the earliest material authority deadline, not merely the time the request was queued or the bundle imported. A replacement grant needs the normal current authorization path. The profile must define whether any ongoing work can continue after a deadline; credential expiry alone does not stop a local child. |
| Cancellation or revocation arrives after execution begins | Record intent and independently observed containment/termination/credential facts. Fencing prevents stale control acceptance, not already accepted provider effects. Preserve uncertain past effects and late evidence; never claim that cancellation undid a write or proved there was none. |

The first two connected cases belong to Security/Policy/Runner under SB-02,
SB-03 and SB-08; they cannot be delegated entirely to OQ-007. The disconnected
trust/clock/transfer cases additionally remain gated by OQ-007/SB-04. Their
existing requirement owners and refusal posture make these **covered with
existing rules and unresolved profile qualification**, rather than an
additional unowned architectural responsibility. A profile missing these exact
definitions must not be advertised as enforcing prompt revocation or equivalent
current-authority guarantees. No actual latency bound was measured here.

Human reconciliation also cannot manufacture historical truth. A08 lines
167–179 permits scoped human reconciliation or renewed authority when a tool
cannot prove outcome. Read with workflow A03 lines 349–355 and the family
evidence-class rules, a human statement is attributable human evidence, and
risk acceptance does not repair missing observation. If no reliable receipt or
authoritative absence exists, the original effect outcome remains unknown. A
human may explicitly authorize a new invocation while accepting that ambiguity;
the system must not label the original effect absent or the replay proven safe
solely because permission was renewed. This distinction is **covered with the
existing evidence/authority rules** and belongs in the A08 acceptance cases.

## Claim-separated conclusion

**Design validity:** the independent-capability, narrow-import, optional-suite
composition is coherent for the selected review outcome. Domain ownership and
downstream authority remain separate. No additional broad framework is needed.
VW-01 and VW-02 are genuine missing protocol responsibilities and should be
closed before these workflow boundaries are treated as a complete implementable
design. The already recorded qualification gates should remain intact.

**Implementation conformance:** not established. This review did not execute a
capability, suite workflow, malicious payload, lease race, export or restore.
Capability status records and existing test receipts do not prove any such
behavior. The absence of a complete suite implementation is an explicitly
stated stage boundary, not a new defect raised here.

**Operational/security/product qualification:** not established. No supported
BOM, cross-mode parity, actual containment, reliable revocation propagation,
trusted offline clock/replay recovery, retention approval, customer workflow
benefit, legal conclusion or release readiness follows from this report. Those
remain with their declared owners and exact evidence gates. Only this new
report was written by the reviewer.
