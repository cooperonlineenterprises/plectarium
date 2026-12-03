# Technology, security, deployment, and recovery decisions

> **Independent verification update:** read this design with
> [DEC-0008 corrections](verification/design-corrections.md) and the
> [prioritized verification handoff](verification/follow-up.md). Original
> pre-correction bytes are preserved in verification/history. Design adoption
> remains separate from implementation and qualification.

Date: 2026-09-26. Scope: suite OQ-002–OQ-007 and A07–A10, supporting A01–A06.
Owner: Plectarium; TASK-0006. This is supporting decision analysis. The owning
decision record and integrated coverage register determine adoption status;
the recommended dispositions below do not impersonate approval. No service,
provider, production resource, wire schema, immutable pin, or capability
implementation was changed by this investigation.

## Governing baseline and decision order

The governing sources are live `AGENTS.md`, `.agent/policy.json`,
`.agent/context.json`, accepted DEC-0001–DEC-0004, and the accepted product
packet: invariants, ADR-003–ADR-006, `ARCHITECTURE.md`, `ROADMAP.md`,
`RELEASE-CRITERIA.md`, and the specifications cited below. DEC-0003 selects
Python only for the internal contract foundation; it does not choose the
application stack. The observed repository contains that internal library,
not a control plane or qualified runner. Target documents establish intent;
neither they nor the prototype below demonstrate runtime conformance.

The accepted S2 milestone is one exact discovery → plan → approval → lease →
execution → durable result path, followed by failure tests. S3 expands the
experience and modes. S5 mature-v1 still requires local, hosted, private-runner,
customer-controlled, and air-gapped equivalence plus all required release
gates. A narrow S2 cannot be relabeled the supported mature release.

Use the shared scenarios in [workflow-options.md](workflow-options.md):

| Scenario | Requirement before selecting infrastructure |
|---|---|
| SC1: standalone exact fixture | No product account or network is required for available offline capability work. Identity, installation, evidence and troubleshooting survive the absence of Plectarium. |
| SC2: composed change review | A maintainer obtains Verity, Titra and Ortha results for the same frozen subject; optional Sibyl aggregation preserves upstream conclusions. Suite scheduling and display do not interpret specialist meaning or authorize downstream release. |
| SC3: offline transfer, version and recovery | Exact coordinates and authority survive disconnected transfer, stale versions and failed reporting. A Titra-like permitted disposable test effect may happen before its report is durable. This is a design scenario, not permission for production writes. |

These establish small metadata transactions, potentially large immutable
artifacts, long-running external processes, short control requests, offline
operation, bounded credentials and untrusted inputs. A07–A10 set requirements;
OQ-002–OQ-007 select implementations or record the precise remaining gates.
Infrastructure adoption is conditional on these premises, not current code
familiarity. Shared-contract changes stay in the family repository and require
its change control; this pass adds no consumer schema fork.

<a id="A07"></a>
## A07 — Enforcement across trust boundaries

**Existing answer / remaining issue.** ADR-006 and the identity, runner and
approval specifications require tenant isolation, exact plan binding and
opaque credentials. They do not yet choose a complete enforcement stack or
prove resistance to malicious components. Required outcome: an untrusted
manifest, runner result, tenant request or capability cannot acquire authority
by claiming it. Ownership, evidence preservation and deny-on-unknown profile
support are eligibility conditions.

| Option | Advantages | Costs, failure implications, alignment |
|---|---|---|
| Capability checks its own permission document; run as ambient host user | Minimal process overhead; useful cooperative diagnostics | Cannot constrain a faulty engine or hostile project; ambient credentials and host access exceed the plan. Ineligible as the isolation boundary. |
| Suite authorization plus hardened rootless OCI isolation on a shared host | Portable Linux packaging; explicit mounts, identities, seccomp, resource and network policy | Shares a kernel; not proof against hostile tenant code. Eligible for narrowly trusted workloads only after profile tests and an explicit threat decision. |
| Layered authorization plus fresh VM isolation for hostile project execution, with restricted process/container inside | Separates tenant kernel boundary; keeps provider authority outside runner claims; works with customer-owned runners | Cold-start/memory/operational cost; does not eliminate host compromise or hardware side channels. Best fit for untrusted multi-tenant execution; exact runtime remains a qualification choice. |

**Selected answer.** Adopt the layered enforcement design. Before any dynamic discovery/doctor/planning
code runs, VNV-01 requires an independently admitted fixed envelope and runner/OS
confinement; it is not the later capability-authored execution-plan approval.
Provisionally prefer
a fresh VM per tenant execution session for hosted untrusted project/browser
execution; do not require a VM for every offline metadata read. A platform may
offer a profile only after showing equivalent required controls. Capability
and tool permissions still apply in direct CLI operation; a cooperating CLI's
self-check is never described as a sandbox against its own compromise. Local
standalone users may supply an independently usable sandbox/runner without
requiring the Plectarium service.

| Boundary | Enforcer and necessary check | Failure containment and residual trust |
|---|---|---|
| Web/CLI/API → application services | Validated principal, tenant membership, exact resource and action, plan digest, approval validity and accepted permission subset | Reject untrusted tenant IDs and stale approval; every transport calls the same authorization service. Authentication alone is insufficient. |
| Service → control store / object store / cache / events | Tenant-qualified keys and repository APIs; transactional authorization; database row policy as defense in depth; short-lived object access after recheck | No shared content existence oracle, global idempotency key, unrestricted presigned path or cross-tenant cache. Database admin compromise remains privileged compromise. |
| Scheduler → runner | Authenticated enrollment, exact runner tenant/profile/artifact, expiring lease, fencing epoch/token, output target and no ambient secrets | Registration is not approval. Unknown/mismatched profile or lease is rejected. Stale runner cannot finalize current result. |
| Broker → underlying tool | Independently validate runner identity, tenant, approved audience/scope/TTL and lease validity; mint least-privileged credential just in time | A broker must not trust arbitrary runner strings. Revocation and expiry bound continued access; server-side read-only credentials prevent writes even if capability lies. |
| Runner → capability | Enforce allowlisted immutable input mounts, separate output directory, no host/socket mounts, resource/process limit, egress destination policy and child lifetime | Out-of-process isolation, non-root execution and safe extraction precede invocation. An untrusted capability cannot be the sole enforcer of its own restrictions. |
| Capability → tools | Resolve exact operation, recheck plan/input digests, pass narrowed arguments, use constrained credentials and environment | Underlying filesystem, kernel, network and provider/tool authorization enforce actual effects. Remove inherited credentials. Tool behavior outside stated bounds is an incident. |
| Result → catalog / display / export | Before canonical persistence or normal export, enforce content classification, minimization and secret rejection; then recompute digest, validate producer/subject/completion and tenant binding, escape untrusted display content | Secret-bearing native/raw bundles fail normal admission/export; producer identity preservation does not override secret confinement. A signed malicious claim remains a claim. Neither a result nor successful validation issues a new approval. |

Evidence preservation applies to admissible content. Producers redact secrets
before canonicalization, checksumming and signing. Normal ingestion and export
must reject a secret-bearing raw/native bundle before it enters canonical
storage, normal caches, telemetry or export packages; a producer's signature
does not exempt it. Inspect untrusted bytes only through a bounded, isolated
admission path, outside the normal artifact namespace. Secret detection creates
a minimal secret-free incident record with safe identifiers and reason codes,
never the value or matching snippet. Sensitive incident custody, if separately
required, follows explicit incident authority and cannot become ordinary result
retention by calling it quarantine.

Do not rewrite a secret-bearing signed result in place and retain its identity.
The producer must issue a sanitized successor, or an authorized transformation
may produce a sanitized derivative with a new content identity, explicit
redaction/provenance/limitations and any new signature. The original signature
does not authenticate those changed bytes. Normal export rechecks admissibility
and authorization, including older accepted content; evidence-preservation
language never demands exporting a discovered secret. Classification, bounded
formats, producer controls and negative fixtures complement scanning; a clean
scanner result alone is not proof that arbitrary bytes contain no secret.

Runner operator/root can falsify process observations or steal exposed
credentials within their remaining scope. Enrollment or hardware attestation
does not make a malicious operator trustworthy. Managed-host claims require
operator controls and independent provenance; customer-run results record the
customer trust domain. A compromised control plane could misuse authority it
already holds: minimize it, separate signing/broker roles and preserve external
tool denials. It cannot be made harmless by a policy document alone.

**Evidence and limits.** Product `spec/identity-tenancy-and-access.md`,
`spec/request-plan-and-approval.md`, `spec/runner-coordination.md` and
`GATE-TENANCY`/`GATE-RUNNER` establish the obligations. PostgreSQL documents
privileged row-policy bypass and constraint side channels; row policy cannot
replace service checks ([S04](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)).
Sandbox documentation distinguishes syscall isolation, network/resource
controls and residual hardware/host risks
([S10](https://gvisor.dev/docs/architecture_guide/security/)). The VM preference
is a design judgment, not a comparative benchmark or security assurance.

**Owner, example, failure.** Plectarium Security/Runner owners own enforcement;
each capability owns its declared operations; tool owners own provider access.
SC2 Titra may execute approved tests in a disposable environment; a test trying
to read another tenant's artifact, reach an undeclared origin or obtain a
database writer credential must fail at an independent boundary. A forged
runner success report must not pass subject/lease/content checks.

**Acceptance / next action / reconsideration.** T01 must trace and negatively
test each row for every offered profile, including symlink/path escapes,
host-socket access, metadata/credential endpoints, tenant collisions,
credential replay, forked children and partitioned runners. Seeded-secret
fixtures must fail ingestion/export before canonical persistence and leave no
secret in logs, caches or incident records; sanitized derivatives must receive
new identities and cannot inherit an invalidated signature. Security review
must state residual host trust and measured sandbox compatibility/overhead.
Revisit the specific VM default if equivalent threat protection and lower
cost are demonstrated, not merely because a container starts faster.
Recommended disposition: **Accepted** for enforcement responsibilities after
local adoption; **Provisional** for VM implementation direction pending T01.

<a id="A08"></a>
## A08 — Separate execution effects from reporting success

**Existing answer / remaining issue.** ADR-004 already chooses at-least-once
delivery, immutable attempts, fencing, honest completion and reconciliation.
The remaining issue is an external effect that commits before reporting, plus
recovery when the process, lease, report, upload and control transaction fail
independently. An exactly-once execution promise is ineligible.

| Option | Advantages | Costs and counterexample |
|---|---|---|
| Retry every timeout; deduplicate the control result | Simple apparent availability | Tool can act twice while reporting neither success; control CAS does not prevent tool effects. Violates truthful state and replay rules. |
| Never retry or reconcile | Avoids deliberate duplicate execution | Loses recoverable read-only work and leaves committed results undiscoverable. Does not satisfy practical recovery. |
| Fenced control transactions plus an explicit uncertain-effect hold and evidence-based reconciliation | Recovers replay-safe work; preserves ambiguity; lets tools supply durable deduplication | More operator states and late-arriving evidence; some attempts require human investigation. Selected. |

**Selected answer.** Reaffirm ADR-004 and apply ADR-008's corrections. Within
its verifiable admitted horizon, a tenant+operation idempotency key binds the
canonical request digest; a different digest conflicts. VNV-02 couples that
horizon to retained identity and every relevant executor. Purged results remain
unavailable; unknown/expired key state refuses rather than starting new work.
Each new attempt has a new ID and fence.
Persist job transition and outbox intent in one transaction; queue delivery
and consumers are idempotent, but delivery acknowledgment is not execution
proof. Artifact bytes upload to an attempt-scoped staging area, are verified under a
publication reservation, then referenced from a compare-and-set finalization
transaction serialized with deletion claims. VNV-04 binds exact object generations
and prevents provider lifecycle/cleanup from bypassing that ownership transition. Orphaned or
stale-fence bytes remain quarantined, never automatically accepted.

| Observed failure | Required state and action | Permitted recovery evidence |
|---|---|---|
| Crash before committing job+outbox | No committed work exists | Retry same request under its idempotency key. |
| Outbox committed, delivery/ack lost | Committed intent remains; delivery may duplicate | Resend; consumer deduplicates event and checks current aggregate revision. |
| Runner heartbeat/report lost | Execution may still exist; lease expiry is not process death | Reconnect, inspect bounded runner/tool records, revoke credentials; replay only under the accepted replay-safety rule. |
| Tool effect committed, success report lost | Effect outcome is unknown; prevent automatic retry | Query tool by the same durable operation key, accept independently verifiable receipt, or obtain scoped human reconciliation. An absence query counts only if the tool guarantees authoritative absence. |
| Result bytes uploaded, control finalize lost | Unaccepted bytes exist | Revalidate exact attempt/fence/identity/digest and CAS finalization; stale bytes remain quarantine evidence. |
| Cancellation races completion | `cancel_requested` remains intent; final outcome may legitimately be completion | Confirm process termination or reconcile actual result. Cancellation never promises rollback of an already completed effect. |
| Restore old control database | Old leases/credentials may still be live | Stop scheduling, establish a new accepted fencing epoch, revoke/expire old authority, re-enroll/reconcile runners before resuming. No epoch rollback from backup. |

A tool that supports a durable, scope-bound idempotency key can make a repeated
operation effectively single-effect within that tool's documented window.
Use the *same logical operation key* across attempts; a new attempt ID alone
is not that key. Verify retention and query semantics of the downstream key.
Fencing only protects a tool when the tool or a trusted proxy enforces it.
When neither reliable outcome lookup nor idempotency exists, hold and request
exact renewed authority; do not describe a blind retry as safe. Do not perform
an automatic compensating action: it may add effects and needs its own plan
and approval. Unexpected prohibited effects trigger quarantine and incident
handling, not this path as permission to continue them.

The current `job.schema.json` deliberately has no `unknown` state. Use current
job lifecycle states truthfully and record uncertainty in permitted
limitations/events pending a governed successor design for typed attempt
reconciliation metadata: effect outcome, evidence references and retry
eligibility. If a job is terminal `failed`, the meaning is orchestration
failure, not proof of zero external effect. Do not silently add enum values or
claim the current schema fully expresses this richer model. Exact wire changes
remain **Proposed** in T02 until schema/change-control review.

**Evidence, owner, example and failure.** Plectarium Jobs/Runner/Operations own
reconciliation; capabilities declare replay semantics; downstream tools own
their deduplication guarantees. SC3's test-resource effect followed by a lost
report demonstrates why execution and reporting are distinct. Experiment X1
below executes a small transaction model, including two external simulated
effects and zero success reports. It supports the logical counterexample,
not real tool behavior or crash durability.

**Acceptance / next action / reconsideration.** T02 needs fault injection at
every table boundary, duplicate/cancel/late-upload races, restore with a live
old runner, stale credential denial, and both idempotent and non-idempotent
tool stubs. Assert one accepted current result, preservation of all attempts,
no false `cancelled`/complete claim and no unapproved retry. Add a property
test that control fencing cannot be advertised as external effect fencing.
Reconsider the hold only for a named tool with evidence of stronger semantics.
Recommended disposition: **Accepted** for the logical rule after local
adoption; implementation qualification is outstanding.

<a id="A09"></a>
## A09 — First milestone and supported release deployment modes

**Existing answer / remaining issue.** ADR-006 and `RELEASE-CRITERIA.md` already
require all five modes. Resolve delivery sequence and install/operate/recover
details without redefining mature-v1.

| Option | Benefit | Cost / eligibility |
|---|---|---|
| Hosted-only first supported mature-v1 | One operational environment and easy updates | Violates independence, no-account operation and accepted mode gate; ineligible without a deliberate successor to those commitments. |
| Implement every mode in the first vertical checkpoint | Finds differences early | Delays proof of core workflow; confuses S2 with mature release. Eligible but unnecessary coupling. |
| Local S2 checkpoint, port contract tests early, all five modes before supported mature-v1 | Fast complete workflow plus preserved target; isolates packaging/provider costs | Requires explicit mode matrix and honest unsupported states until qualification. Selected. |

**Selected answer.** Reaffirm the roadmap and deliver local S2 first. No
account, license activation, identity lookup, telemetry endpoint or remote
schema fetch is required for an already installed offline-capable operation.
A network-dependent capability remains honest about missing network/evidence;
offline does not magically turn a browser or provider operation into an
offline result. Unsupported local profiles fail closed or offer a separately
approved qualified runner, never silently execute with broader access.

| Mode | Install and authentication | Credentials and storage | Updates, export and recovery |
|---|---|---|---|
| Standalone capability | Capability-owned versioned CLI/CI artifact and its own dependencies; OS/CI principal; no suite account | Capability-owned input/output locations and directly configured least-privileged tool credentials | Capability release/update policy; export its canonical result and evidence; suite absence must not prevent verification/troubleshooting. |
| Local Plectarium | Self-contained, version-pinned CLI bundle with explicit local tenant/OS principal; UI optional | Per-user permission-restricted state directory, SQLite and filesystem content store; OS-backed credential broker or explicitly supplied ephemeral reference; no secrets in archive | Explicit signed offline update bundle, pre-migration snapshot; portable export includes schemas/locks/manifests/results/audit needed for verification; separate protected key backup. Restore resets runner authority epoch and reconciles. |
| Hosted control plane / hosted runner | Operator-managed deployment; organization-configured OIDC and separate workload identities | PostgreSQL/control queue, CAS object store, tenant/region controls; broker-issued scoped credentials; isolated execution | Explicit server/runner version compatibility; rolling migration only with tested rollback; tenant export and independent verification; operator backup+restore exercise. |
| Hosted control plane / private runner | Customer installs exact runner bundle; outbound authenticated enrollment with tenant binding | Customer keeps resource credentials and runner data where configured; uploaded evidence follows explicit residency policy; runner accepts bounded leases | Independent runner update with compatibility checks; reconnect spool/reconcile; hosted recovery cannot make stale private work current. |
| Customer-controlled control plane | Same server artifacts and contracts; local IdP or configured enterprise OIDC; dedicated administrative recovery principal | Customer selects regional storage, broker and operations; reference PostgreSQL/object adapter, no vendor account dependency | Offline or connected signed updates; customer-owned export/backup/restore runbooks; no hidden vendor control channel. |
| Air-gapped | Preverified complete distribution including transitive runtime, exact capability artifacts and schema/BOM/trust data; local principal or in-boundary IdP | Local broker, local control/content stores and signed transfer bundles; no fallback network calls | Explicit media import/export; trust/replay/rollback ledger; retain last verified install and recovery package; incomplete/expired trust information prevents new approval/execution but does not erase historical bytes. |

Local and air-gapped keys need a recoverable user-owned backup; exports of
evidence do not automatically include private signing keys or credentials.
Uninstall must distinguish deleting binaries from authorized data/key purge.
Local trusted UI binding must defend against other local users/web origins;
`localhost` is not an authentication method.

**Owner / evidence / uncertainty.** Distribution/Operations/Security own mode
qualification; capabilities retain packaging ownership. The mode table is
design, not existing installers. Exact OS/architecture support remains
unassessed; candidate qualification starts Linux x86-64/arm64 servers and
macOS arm64/Linux local clients, adds native Windows only on equivalent profile
and packaging evidence. This candidate matrix is not permission to drop an
already promised capability platform. Virtualized Linux profiles on other
hosts must be labeled and benchmarked, not represented as native isolation.

**Acceptance / next action / reconsideration.** T03 must exercise SC1–SC3 with
network physically denied; freshly installed no-account operation; exact
artifact reproduction; expiring credentials; update interruption; export to a
separate machine; content-identity-preserving restore and stale lease denial.
All five modes pass `GATE-MODES` before mature-v1; platform support is published
only after qualification. New customer requirements may add a mode/platform,
not silently weaken existing semantics. Recommended disposition: **Accepted**
for release scope and staging; **Provisional** for candidate packaging matrix.

<a id="A10"></a>
## A10 — Workload, portability, performance and cost requirements

**Existing answer / remaining issue.** The packet names indicators, quotas and
capacity tests but gives no measured load, customer population or accepted
budget. Select a reversible technology direction using explicit design
envelopes. No production throughput, cost, latency or durability is measured. Staffing and
operator expertise are unknown assumptions, not established team facts. The
VNV-07/VP-08 criteria distinguish capability-job from workflow throughput and
require a small comparative packaging probe before public runtime stabilization.

| Input class | Current evidence / requirement |
|---|---|
| Measured | Only X1's logical transaction outcomes on one local interpreter. No throughput or reliability measurement was collected. |
| Observed | Internal Python contract library; no deployed control plane. Source claims about databases, identity and signing in S01–S12. |
| Proposed S2 envelope | One tenant, one local control process, up to 4 active capability jobs, 1,000 retained job records, 100 MiB ordinary result bundle and an explicit 1 GiB large-artifact streaming test. These are test inputs, not product limits or user research. |
| Proposed server qualification envelope | 100 active tenants, 1,000 registered runners, 100 concurrent jobs; separate short-job admission target of 10/s sustained and 50/s for a 10-second burst, subject to the duration/queue assumptions below; 100 metadata events/job; 10 MiB median / 1 GiB large result. Test sensitivity at 0.1× and 10×, plus skewed large tenants. |
| Required correctness | Tenant isolation, immutable content, atomic outbox, bounded memory while streaming, no lost acknowledged control intent, exact permission semantics, export and restore before any benchmark win counts. |
| Operational/portability requirements | No compulsory broker/orchestrator/IdP for local mode; offline dependency closure; upgrade/rollback runbooks; current supported dependencies; bounded idle footprint; same domain semantics on supported platforms. |

The execution premise is explicit: with concurrency `C` and mean occupied
runner time `E[S]`, the ideal capacity ceiling is `C / E[S]` jobs/s before
scheduling, failures and resource heterogeneity. The proposed short-job fixture
uses mean 5 seconds, so 100 slots give a 20/s ideal ceiling and 10/s uses about
50 slots on average. This is a synthetic control-plane stress case, not a claim
that real specialist jobs last 5 seconds. For a mean 60-second SC2 workload,
100 slots give only about 1.67/s; the proposed sustained arrival target is
1/s, about 60 occupied slots. Offering 10/s to that workload is an overload
test, with backlog initially growing about 8.33/s once all slots are busy.
At 10× duration (600 seconds), capacity falls to about 0.167/s; unchanged
admission must queue, reject or add qualified capacity, not conceal overload.

Proposed load fixtures bound waiting work at 1,000 jobs globally and 100 per
tenant, in addition to active-job quotas; these are experiment settings, not
production quota defaults. Durably accepted waiting jobs report `queued`,
with queue age and reason visible. Once a configured bound is reached, reject
further submissions with a stable quota/backpressure problem and a retry hint;
never acknowledge acceptance and then drop work. Retrying the same accepted
idempotency key returns that job. Fair scheduling and weighted/resource limits
must prevent a large tenant from consuming all slots. The 50/s burst lasts
10 seconds and then returns to the applicable sustainable target. Measure
actual queue growth/drain and end-to-end latency separately from API latency;
admission latency cannot stand in for execution throughput.

Storage estimates also need duty cycle. A **separate illustrative usage case**
of 10,000 jobs/day averages about 0.116/s; if concentrated at 10/s, it occupies
1,000 seconds/day (about 1.16% duty cycle). At a fixed 10 MiB mean output per
job and a hypothetical 30-day window, it produces about 2.86 TiB. Truly
continuous 10/s is 864,000 jobs/day, 86.4 times that usage, and about
247.2 TiB over 30 days. The cost calculation uses an assumed mean, not the
qualification table's median; a heavy artifact tail requires its measured
mean and explicit large-object cases. Both estimates exclude copies, indexes,
compression, backups and egress. They are **arithmetic assumptions, not
retention defaults, measured demand or vendor quotes**. A 10× mean artifact
size multiplies either storage estimate by ten. Quotas, streaming, data
minimization and explicit retention selection are consequently essential.
Evaluate cost as control-store+backup, object
GB-month+requests+egress, runner CPU/memory minutes, identity/key services and
operator labor. Do not invent regional prices or a monthly customer budget.

| Runtime option | Strengths | Costs / decision implications |
|---|---|---|
| Python modular application services and CLI, bundled runtime | Same application logic usable embedded/offline and as a service; mature stdlib filesystem/SQLite/JSON support; orchestration spends most execution outside the process | Runtime/dependency packaging and startup; CPU-heavy control paths need profiling; cannot assume async framework solves security or durability. |
| Go services, CLI and runner | Single-binary distribution and bounded runtime; attractive for small agents and cross-compilation | A second schema/identity implementation or binding to existing library needs interoperability tests; not proven necessary for workload. Compile target alone does not qualify OS isolation. |
| TypeScript service and CLI | Shared language with browser experience; rich web ecosystem | Node runtime/dependency closure for offline installs; browser reuse offers little benefit to authority/data storage logic; packaging and native adapters still needed. |

**Selected answer.** Provisionally choose Python for the S2 modular application
services and suite CLI, keeping capability execution outside the process and
storage/identity/runner ports explicit. The grounds are the I/O/orchestration
workload, shared local/server semantics and avoiding an unnecessary second
authority implementation. Existing Python contract reuse lowers migration
cost but is not the governing rationale. Keep public wire encoding
interoperability separate from this implementation choice. Select a service
framework when the first API projection task has measured requirements; no
particular browser framework follows from this decision. Choose the runner
language after the separate packaging/isolation probe, rather than assuming
all components must use Python.

Proposed engineering test targets: local metadata CLI action p95 ≤1 s excluding
first installation and capability runtime; server metadata API p95 ≤500 ms;
approval-to-eligible-lease p95 ≤5 s excluding policy hold, quota and offline
runner time; cancellation request recorded ≤1 s and acknowledged by a healthy
connected runner ≤5 s. Measure cold/warm cases separately. Never include human
approval, network downtime or unknown tool completion in a misleading speed
claim. These are tunable test objectives, not release SLOs.

**Owner, acceptance and next action.** Architecture/Operations/Product own T04:
capture real SC1/SC2 distributions, repeat at proposed/sensitivity loads, record
hardware/runtime/configuration, p50/p95/p99, error rate, queue age, bytes,
resource utilization and cost assumptions. Compare Python and one small Go
packaging probe only if cold-start/footprint/portability threatens the target;
do not build two control planes. Test memory independent of artifact size and
document backpressure. Failures that change storage topology or staff burden
must update OQ-003; use measured evidence to set OQ-006. Revisit Python before
public packaging stabilization if the signed offline distribution, acceptable
startup or supported OS profile cannot be achieved. Recommended disposition:
**Provisional**, bounded to the stated workload and qualification.

<a id="OQ-002"></a>
## OQ-002 — Authentication and policy providers

**Problem / required outcome.** Authenticate humans and workloads across all
modes without tying independent capabilities to a hosted account. Keep
identity assertions separate from suite-owned permission semantics. Tenant
model and A07 are prerequisites; enterprise procurement is not supplied.

| Option | Benefits | Costs / alignment |
|---|---|---|
| One mandatory hosted identity and policy service | Fast centralized account administration | Offline dependency, vendor/outage/data-residency coupling; ineligible as the sole identity path. |
| Build suite passwords/identity lifecycle and policy stack | Complete control, self-hostable | Password, MFA, recovery and federation security burden duplicates established systems. Not justified by current scope. |
| Local OS-principal adapter plus standards-based OIDC for multiuser, suite policy port | No-account local use; organizational IdP choice; same tenant/action rules across transports | OIDC configuration, token validation and mapping need tests; customer provider configuration remains external. Selected. |

For policy, compare an in-process deterministic allow/deny/subset evaluator,
an embedded/sidecar OPA policy engine and a mandatory remote policy service.
The evaluator is sufficient for exact plan permissions, roles, resource scope,
expiry and explicit self-approval policy; it has the fewest local dependencies.
OPA offers mature policy distribution for complex organizational policy but
adds language/runtime/version coordination. Remote-only policy fails offline
requirements. **Select the deterministic evaluator behind a provider-neutral
decision port initially; permit OPA later when concrete policies justify it.**
Provider decisions can narrow accepted permissions but cannot override suite
invariants. Persist policy identity/version/input digest and decision evidence,
not an unbounded policy callback or secret-bearing context.

Human login uses OIDC authorization code + PKCE, validated issuer/audience,
state/nonce and bounded sessions; identity is `(issuer, subject)`, not email.
Tenant membership, roles and approval rights come from explicit configuration,
never an unverified token tenant claim. Runners use enrolled machine identity
and mutually authenticated short-lived credentials; a human ID token is not
a runner credential. SPIFFE-compatible identity can be an adapter, not a
required control-plane installation. Local CLI maps verified OS identity to
an explicit local tenant; first-use configuration names who may self-approve.
No universal implicit self-approval is adopted. A missing policy configuration
denies scheduling requiring that decision, while permitting configuration and
historical read access within local authority.

**Evidence / owner / failure.** Identity/Security own implementation. OIDC
defines identity claims and validation; OAuth security guidance recommends
modern code-flow defenses ([S05](https://openid.net/specs/openid-connect-core-1_0.html),
[S06](https://www.rfc-editor.org/rfc/rfc9700.html)). OPA documents local deployment
forms ([S07](https://www.openpolicyagent.org/docs/deploy)); SPIFFE documents
workload identity, not business approval
([S08](https://spiffe.io/docs/latest/spiffe-about/overview/)). SC2 a valid identity
from the wrong issuer or tenant must not approve a plan; SC1 no IdP availability
is needed. These sources support interface feasibility, not any vendor's cost
or compliance fitness.

**Acceptance / next action / trigger.** T01/T05 cover wrong issuer/audience,
nonce replay, membership removal, stale policy, expired approval, token theft,
runner impersonation and local account migration. Explicitly choose a real
enterprise provider only after required SSO/MFA/provisioning/residency/support
criteria and cost are supplied; that procurement choice is an external
decision, not a blocker to the adapter. Reconsider evaluator extraction for
real policy complexity, independent policy ownership or measured latency;
reconsider provider support on customer requirements. Recommended disposition:
**Provisional** for adapters/evaluator; **External decision required** only
for a named commercial/customer provider commitment.

<a id="OQ-003"></a>
## OQ-003 — Queue, transactional and object storage

**Problem / required outcome.** Provide atomic control state+outbox intent,
leases, tenant-scoped deduplication and immutable large artifacts without
making local or disconnected operation require a cloud service. A08–A10 set
the semantics, envelope and cost factors; no production load is measured.

| Option | Benefits | Costs / selection |
|---|---|---|
| SQLite + filesystem in every mode | Very low operational burden, excellent single-host portability | Single writer and host-local locking constrain multi-instance/HA operation. Select for local/single-process air-gap appliance, not general multi-tenant hosted scale. |
| PostgreSQL everywhere, including local user installs | One transaction implementation and operational model | Forces database service management on no-account local users; unnecessary idle/admin burden. Credible customer appliance option, not local default. |
| SQLite/local filesystem + PostgreSQL/server queue + content-store adapter | Fits local simplicity and server concurrency; same semantic contract tests; few server moving pieces | Two implementations need equivalent transaction tests; backups differ. Selected provisional baseline. |
| Database plus dedicated broker plus managed/vendor object stack from day one | Independent broker scale/routing and operations ecosystem | More failure/recovery, dependencies and offline packaging; broker still cannot be canonical truth. Add only on measured trigger. |

**Selected answer.** Use a tenant-scoped transactional job/outbox/leased-queue
store in the same database initially. Local: SQLite with durable transaction
settings and a content-addressed filesystem. Server: PostgreSQL, transactional
outbox and leased queue tables, `FOR UPDATE SKIP LOCKED` only for eligible
queue claims; durable state/events remain canonical. Notifications are hints,
never required for recovery. Use small bounded queue transactions with explicit
fairness and quotas; do not hold a transaction while a capability executes.

Content port: streaming put-if-absent, digest/length validation, authorized
read, attempt staging, promotion, tombstone/purge, explicit durability/error
semantics. Local filesystem requires same-filesystem staging, safe paths,
exclusive/atomic installation and directory/data synchronization behavior to
be verified. Server defaults to an S3-shaped object adapter, not a commitment
to AWS or an assumption that every “S3-compatible” product has identical
consistency, conditional-write, encryption, residency or retention semantics.
Qualify each provider, pin its implementation/configuration, and reject a
provider lacking the required operations. Store domain payload bytes opaquely.
Do not place large artifact bytes inside queue messages or database rows.

Use tenant-qualified metadata and object authorization, with no cross-tenant
physical deduplication initially. This trades storage savings for simpler
confidentiality and purge accounting. Add deduplication only with side-channel,
authorization and retention evidence. PostgreSQL row policies strengthen but
do not replace service checks; connection pooling must reliably set/clear
tenant context. Backup role and ordinary service role are distinct.

**Evidence / limits.** SQLite documents host-local WAL and a single concurrent
writer ([S01](https://www.sqlite.org/wal.html)). PostgreSQL documents queue
claims with skipped locks, which are not a general consistent read
([S03](https://www.postgresql.org/docs/current/sql-select.html)). Conditional
writes are available in Amazon S3, but this does not establish all adapters
([S11](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html)).
X1 shows a minimal atomic outbox/CAS model only. No PostgreSQL, object provider,
broker, filesystem power-loss, load or tenant qualification was run.

**Time-sensitive runtime gate.** SQLite's official WAL page, checked
2026-09-26, reports the WAL-reset fix in 3.51.3 and later, with named backports.
The probe's ambient SQLite is 3.51.0 and is not a qualified WAL runtime. X1
explicitly used `journal_mode=delete`. Any production WAL selection requires a
pinned patched build and concurrency/power-loss evidence; the Python version
alone does not establish its linked SQLite safety. No runtime was upgraded by
this pass ([S02](https://www.sqlite.org/wal.html)).

**Owner / example / failure.** Architecture/Operations own stores and queue;
Security owns tenant controls. SC2 may upload a 1 GiB result while control
metadata remains responsive. A DB commit followed by lost broker notification
must still dispatch; an incomplete upload must never become verified result
content. An S3-compatible provider that silently overwrites an existing key
fails the port, irrespective of its API label.

**Acceptance / next action / trigger.** T06 runs the same command-level
transaction/fence/recovery suite against both stores, tests queue starvation,
poison messages, TTL/restore and object partial writes, and measures A10 loads.
Pin supported versions, prove restore preserves tenant/content identity and
demonstrate no artifact-size memory growth. Add a broker only when measured DB
queue contention/backlog/independent routing needs exceed targets after simple
tuning, or independent operations ownership warrants it. Revisit SQLite for a
local multi-process/HA requirement; a network filesystem is not a workaround.
Recommended disposition: **Provisional** implementation defaults with logical
contracts **Accepted** from existing ADRs.

<a id="OQ-004"></a>
## OQ-004 — Signatures and runner attestation by mode

**Problem / required outcome.** Checksums bind bytes; they do not authenticate
producer identity or make a conclusion true. Define trust tiers, offline
verification and key lifecycle without inventing family-wide signature
mandates or claiming hardware attestation exists. Signing and execution
authority remain separate. Family-owned artifact signature rules still need
their own adoption and pilots.

| Option | Strengths | Limits / selection |
|---|---|---|
| Checksums only everywhere | Lowest key/operational burden; sufficient to detect accidental byte mismatch against a trusted digest | No authenticated cross-boundary producer/update/approval identity. Ineligible as sole control for hostile transport. |
| Hardware attestation and online keyless signing everywhere | Stronger environment evidence and automatic online identity lifecycle where supported | Mandatory online identity, hardware/platform coverage and verifier operations conflict with local/offline baseline. Excessive for local self-produced evidence. |
| Explicit local integrity tier, authenticated organizational signing for trust-boundary exchange, attestation selected by threat | Offline-capable, separates trust dimensions, supports stronger modes without dependency for independent use | Requires key roles, expiry/revocation snapshots, replay tracking and honest unverified states. Selected direction. |

**Selected answer by object and mode.** All artifacts require declared digests
and verification state. A local self-produced result may have
`signature=not_present`; it is not silently `verified`. Release/update bundles,
remote execution transfer/approval bundles and trust-root changes require
signatures under explicitly provisioned signer roles before admission to the
trusted execution path. A tenant may impose stronger result-signature policy;
the suite preserves producer signature absence rather than silently creating
a producer signature. An import-only untrusted artifact may be quarantined for
inspection and must not gain approved support/trust by admission.

Hosted/private runners require authenticated enrollment and authenticated
channel/lease; registration advertises capabilities only. A signed runner
report establishes a source identity to the extent its key is protected, not
proof of process isolation or correct domain behavior. Hardware attestation is
required only for a named threat/policy tier with supported measurements,
freshness challenge, verifier and reference values; otherwise expose
`not_present`/`not_checked`/`unsupported`. No “attested” claim follows from TLS
or an OCI digest. Security chooses the tier with the deployment owner.

Separate release-signing, execution-approval, runner-identity and export-signing
roles; restrict each by tenant/object type. Use established signing formats and
libraries, with pinned algorithms/trust policy and a recoverable rotation plan;
do not invent cryptography or promote the internal canonical encoder to a
stable signing format. Prefer a role-based offline trust root for mandatory
offline paths; online Sigstore-style identity may be an additional release
verification path with a complete verifiable bundle, not the sole dependency.
Exact algorithm/format choice follows the object owner: suite release/update,
approval/lease and transfer profiles need suite security/distribution review and
their contract/verification evidence. Changes to shared producer-result signing
still need the family profile and FQ-005 pilot. Do not fork inner family signed
bytes or make unrelated suite objects wait for Octon; see VNV-05.

**Evidence / owner / uncertainty.** Security/Provenance own suite trust policy;
family owners own shared artifact requirements. RATS separates attester,
verifier, evidence and relying-party appraisal
([S09](https://www.rfc-editor.org/rfc/rfc9334.html)); signature verification
requires explicit identity/trust policy
([S12](https://docs.sigstore.dev/cosign/verifying/verify/)). Neither source
qualifies a Plectarium signer, hardware platform or legal assurance level.

**Example/failure; acceptance/action/trigger.** SC3 valid bytes signed by an
unknown tenant signer are integrity-correct but untrusted; a revoked approval
key cannot make a new execution bundle valid merely because its signature
checks. T07 must exercise wrong signer role, wrong tenant, expired/revoked key,
algorithm downgrade, missing offline trust material, replay and compromised
runner reports. Real CI and Octon result flows remain required by family
FQ-005 for the shared producer-result signing-policy track, not every suite-owned
release/update/approval object. Independent signer/verifier interoperability tests are an additional
suite check, not an invented family implementation-count threshold.
Key-loss/rotation recovery must not restore old execution authority.
Reconsider required hardware tiers only on a concrete threat/customer
requirement and operational support evidence. Recommended disposition:
**Proposed** for new mandatory profiles pending their exact owning
Security/Provenance adoption and verification gates; family-specific policy
pilots remain confined to the shared producer-result track; existing digest/state preservation
is **Accepted** and reaffirmed. A signature is never authorization by itself.

<a id="OQ-005"></a>
## OQ-005 — Retention, residency, purge and legal hold

**Problem / required outcome.** The normative spec explicitly leaves durations,
residency and legal obligations unresolved pending customer needs and qualified
review. This task may choose mechanisms but cannot supply legal authority or
invent an enterprise data commitment.

| Option | Benefits | Costs / eligibility |
|---|---|---|
| Keep all content indefinitely | Simplifies investigation and rebuild | Unbounded cost/exposure; unsupported legal/customer default. Ineligible as a silent default. |
| One arbitrary short duration / region for everyone | Simple cost bound | May destroy required evidence or violate customer requirements; unsupported. |
| Typed tenant policy, explicit provisioning choices and policy-aware purge/hold | Auditable, respects data classes and authority; enables cost planning | Needs customer/legal input and tested lifecycle. Selected. |

**Selected answer.** Require an explicit policy per deployment/tenant covering
control metadata, job events, raw artifacts, canonical results, projections,
caches, audit, exports, backups, credential-related metadata and quarantine.
Record retention duration, residency/location restrictions, deletion authority,
hold source/expiry/review and backup purge treatment. Provisioning cannot claim
privacy-ready production defaults until the relevant owners accept them.
For local development, the user chooses and sees storage location, quota and
retention policy; this does not make “keep forever” a normative default.

Purge is authorized, resumable and auditable: remove authorized bytes and
derived copies/index/cache references; leave only an allowed tombstone;
display `purged/unavailable`, never verified availability. Holdings are
externally authorized facts. Object-lock/WORM mechanisms can enforce an
accepted retention rule but do not decide the rule. Backup expiry, replica
location and restoration of deleted content are part of the deletion plan.
Do not enforce irrevocable legal-hold/retention settings speculatively.

**Owner / evidence / example.** Product/Privacy/Legal plus tenant data owner.
The product's `spec/privacy-retention-and-audit.md` and
`spec/scheduling-quotas-and-retention.md` are authority for mechanisms and the
explicit gate. Object storage documents mechanisms, not legal fitness
([S13](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)).
SC2 deletion of a raw log must mark downstream evidence unavailable, while
permitted digests/lineage remain; a hold may prevent deletion under exact
authority. No legal analysis or customer requirements were obtained here.

**Acceptance / next action / trigger.** T08 obtains named owner decisions per
data class/jurisdiction/deployment, including backup deletion and export.
Then test resumable purge, held bytes, replica/cache deletion, restore without
resurrection, and honest unavailable results under `GATE-PRIVACY`. Revisit on
new data category, jurisdiction, customer contract or storage provider.
Recommended disposition: **External decision required** for actual defaults;
**Accepted** for explicit typed-policy mechanism after local adoption. The
exact external decision is a signed-off policy matrix, not an unspecified
“privacy review.”

<a id="OQ-006"></a>
## OQ-006 — Numeric SLO, RPO and RTO

**Problem / required outcome.** Normative `spec/operations-slos-and-migrations.md`
requires measured workload, dependency budgets, exercises and owner acceptance
before promised numbers. Distinguish engineering objectives from an SLA or
release gate assertion.

| Option | Benefits | Costs / selection |
|---|---|---|
| Publish a conventional availability number now | Easy sales/engineering shorthand | No measured dependency or operating budget; unsupported commitment. |
| Leave every target unspecified until production | Avoids overpromising | No criterion for choosing storage or running a useful qualification exercise. |
| Adopt candidate engineering objectives, measure, then owner-accept SLO/RPO/RTO | Gives experiments pass criteria without claiming service readiness | Needs a follow-up owner decision and budget. Selected. |

**Selected answer.** Use A10's latency/load targets only for initial experiments.
Proposed resilience test objectives: zero lost acknowledged control intent in
a tested single-process crash under the configured durable transaction mode;
server site-loss candidate RPO ≤15 minutes and RTO ≤4 hours; local restore
candidate ≤30 minutes after a verified backup and working replacement host
are available. These are design targets to test and revise, not current
behavior, guarantees, actual measured recovery or promises covering destroyed
local disks without backups. Audit/control/object backup consistency and old
lease invalidation are required regardless of how fast recovery is.

Propose hosted 99.5% monthly availability as a budgeting starting point only,
measured for authenticated control API success within a fixed response bound;
specify maintenance inclusion and eligible request denominator before use.
Keep runner connectivity, human approval time, upstream-tool availability and
capability completion separate; never count a fast failed job as domain
success. Compare 99.5%, 99.9% and stronger targets by redundancy, staffing,
dependency budgets and customer need after measurement. Air-gap delivery uses
batch processing/validation latency and successful bundle reconciliation,
not hosted uptime. No availability number is locally accepted as a release
SLO in this pass.

**Evidence / owner / example/failure.** Product/Operations own service
commitments. No representative performance, restore or failure-rate evidence
exists yet; X1 supplies none. SC3 a quick restore that resurrects old leases
fails recovery even if under RTO; SC2 API health does not imply a private
runner is online. A ±10× load change may change replicas/cost and final SLO
selection; correctness obligations do not change.

**Acceptance / next action / trigger.** T04/T09 collect real workload and cost,
define exact SLI numerators/denominators/windows, establish dependencies and
run backup loss, partial object loss, key outage, restore and partition drills.
Owners select numbers, exclusions and affordable error budgets in a successor
record before `GATE-SLO`/`GATE-RESILIENCE` can pass. Revisit after topology,
workload, retention, provider or customer commitment changes. Recommended
disposition: **Deferred for evidence** for final service targets, with the
listed **Provisional** experiment objectives. No claim is made that an owner
has accepted an SLA.

<a id="OQ-007"></a>
## OQ-007 — Local and air-gapped key/bootstrap experience

**Problem / required outcome.** OQ-007 explicitly prohibits foundational
bootstrap implementation until the transfer contract is accepted. ADR-006
accepts equivalence in principle; current bundle schema provides nonce,
validity window and locks but does not fully specify key roles, trusted-root
rotation, persistent replay/fencing state or verifier policy. Finish a
decision-ready experience and exact next gate without editing the wire schema.

| Option | Benefits | Costs / alignment |
|---|---|---|
| Contact hosted account/key service at install or first execution | Simple online bootstrap/revocation | Violates no-account/no-network mode; ineligible as sole path. |
| Trust every first-seen key on removable media | Very easy first run | Attacker can substitute the first key/package; replay and rollback ambiguous. Insufficient for trusted execution. |
| Operator-verified trust root, offline-verifiable updates, separate signed execution bundle and replay ledger | Independent local use, explicit trust, recoverable rotation and no silent calls | Human fingerprint/root ceremony and key backup; offline revocation freshness must be bounded. Selected. |

**Selected direction.** Ship a complete install bundle with exact transitive
dependencies, capability/BOM/source locks, signed release metadata, verifier
and verification instructions. The operator establishes trust by an
independently verified root/fingerprint or enterprise-provisioned root; a root
contained inside the untrusted bundle is not self-authenticating. Generate
local tenant identity and local signing key under OS-backed protection or an
explicit encrypted file store in the air gap. Record recovery instructions
and protected key backup separately from ordinary evidence exports.

The bootstrap choice does not itself select an update metadata mechanism.
Both following options use an independently verified offline root, complete
offline-verifiable metadata, monotonic rollback state and explicit updates:

| Update mechanism | Advantages | Costs, limitations and selection criteria |
|---|---|---|
| Signed complete-release manifest with hashes, expiry, monotonically increasing release version and antirollback ledger | Small metadata/operating surface; one reviewed complete bundle and one publisher are easy to inspect; credible for a bounded single-release appliance | Key rotation, recovery and compromise containment still need a specified protocol. Independent component updates require reissuing the complete manifest; extending it to delegated publishers and role-specific keys risks building a custom update framework. Prefer if the product remains one publisher updating one indivisible bundle and role separation offers no material benefit. |
| Maintained TUF implementation with root/targets/snapshot/timestamp roles, threshold keys, expiry/version checks and narrowly delegated targets where justified | Established machinery for rotation and limiting compromise scope; suits independently updated suite, runner, runtime and capability distribution metadata; metadata and targets can be carried on offline media | More metadata and key-role operations, expiry handling and dependency qualification; delegation must not bypass exact suite BOM support or tenant policy. TUF does not establish initial root trust, execution authority or latest offline revocation knowledge. |

**Preferred update direction:** a maintained TUF implementation for the mature
suite distribution. The governing target has independent capability artifacts,
separately updated runners and control plane, customer mirrors, offline media
and recovery/key-rotation requirements. Keeping release-root keys separate
from routine target publication, and containing a component-signing compromise,
matters more than avoiding a few metadata files. This is a target-state design
judgment, not evidence of current update volume or multiple staffed publishers.
TUF delegation is optional and should be added only for actual owner boundaries;
the suite's exact compatibility/BOM policy still decides which combinations
may run. Standalone capabilities retain their own release/update ownership.

The simple complete-manifest alternative remains credible for a one-publisher,
indivisible offline bundle. Reconsider in its favor if implementation evidence
shows that complete-bundle updates meet all independent release and key
recovery needs with lower total lifecycle cost. Conversely, do not grow a
custom manifest protocol into ad hoc TUF-like delegation. T07/T10 must pin and
compare a maintained verifier and metadata/rotation vectors against the simple
alternative before accepting the transfer/update profile. No TUF library,
wire format, new signing algorithm or bootstrap implementation is adopted by
this supporting choice; OQ-007 remains **Proposed** under its contract gate.

Keep execution approval/export separately
signed and bound to tenant, principal/role, exact subject/configuration/scope,
plan/permission/profile, source context, contracts/BOM, nonce and validity.
Import is inspect → verify trust/bytes/bindings → atomically record nonce and
monotonic accepted metadata version → queue under the exact approval. A
reimport reports already consumed, not another execution. Result import
matches original attempt/bundle identity and does not create execution rights.

Clock rollback, expired trust/revocation snapshot, missing root or missing
replay ledger fails new execution closed with a concrete recovery message;
historical result inspection remains possible with verification limits shown.
Wall-clock checks alone cannot prevent freeze/rollback. Preserve monotonic
trusted metadata/replay state through recovery; an older backup needs a
documented trust reset with prior leases invalidated and all runners reconciled
before resuming. VNV-03 additionally requires independently current recovery
authority and deletion/restriction facts: a stale-but-present ledger or a counter
incremented from backup cannot establish either. Intentional software rollback requires an explicit authorized
recovery policy and a tested state/schema path, not disabling verification.

**Evidence / owner / uncertainty.** Distribution and Security own suite
bootstrap; family owns shared signature contracts. TUF specifies role-based
update verification and explicitly does not solve initial trust bootstrap
([S14](https://theupdateframework.github.io/specification/latest/)). Its current
retrieved version is 1.0.36 (2026-08-05); no dependency was selected or installed.
Offline verification of a cryptographic bundle is distinct from knowing the
latest revocation state. No physical media, secure clock, key custody, crypto
implementation or usability assurance was tested here.

**Example/failure; acceptance/action/trigger.** SC3 a bundle replay after
restoring yesterday's database must not execute again; an offline user must
receive a recoverable explicit failure rather than an attempted hosted login.
T07/T10 produce the versioned transfer profile and migration, declare exact
canonical signed bytes and algorithm/trust root policy, run the required
offline signer/verifier interoperability tests for the suite-owned transfer,
obtain Security/Provenance owner adoption and accept that contract. Require
CI/Octon pilots additionally only for a claimed host integration or a changed
shared producer-signing policy; neither owns unrelated suite approval/update bytes.
Only then implement bootstrap. Run loss/rotation/revocation, rollback/replay,
clock, hostile archive path/size and no-network tests plus a fresh-user
recovery exercise. Reconsider the ceremony for actual customer key custodians
and trust tiers, without weakening authenticated first trust. Recommended
disposition: **Proposed**, explicitly blocked from implementation by the
transfer-contract acceptance gate; all next steps are defined.

## Dependency-ordered handoff

These IDs are analysis work items; the integrated backlog may map them to
canonical packet tasks without losing their completion criteria. They are
not authorization to execute external effects.

| ID | Depends on | Owner / work | Completion evidence |
|---|---|---|---|
| T01 | SC1–SC3, A07, OQ-002 | Security + Runner: principal/tenant/threat map, auth/effect controls and profile probe | Negative tests at every trust boundary, residual-trust review and platform support matrix. |
| T02 | A08, T01 | Jobs + schema owner: typed effect uncertainty and recovery metadata successor | Reviewed version/migration proposal; injected failure matrix and no automatic unsafe replay. |
| T03 | SC1/SC2, A09 | Distribution + capability owners: exact local installation and real capability vertical workflow | Fresh no-account/offline install, independently usable CLI, export/import, plan/result equivalence and S2 failure tests. |
| T04 | A10, T03 | Architecture + Operations: representative workload/packaging benchmark | Recorded distributions and environment; measured percentiles, cost model and sensitivity; runtime/storage selection reaffirmed or superseded. |
| T05 | T01 | Identity: OIDC/local adapters and deterministic policy port | Provider-independent conformance plus explicit enterprise provider criteria; no hidden remote identity fallback. |
| T06 | T01/T02, A10 | Storage + Operations: SQLite/PostgreSQL/object adapters | Patched pinned runtimes, shared transaction/fence/object tests, migration/restore, measured queue behavior and tenancy negative tests. |
| T07 | A07 and exact suite object/authority contracts | Suite Security/Distribution/Policy: suite signing and transfer trust; separate family producer-policy track | Suite offline signer/verifier and key-lifecycle evidence plus owner adoption; FQ-005 CI/Octon remains only on shared producer policy, FQ-010 on actual host integration. |
| T08 | Data-class inventory / customer requirements | Product + Privacy + qualified Legal + tenant owner | Accepted duration/residency/hold/purge/backup policy matrix, then executable purge and resurrection-prevention tests. |
| T09 | T04/T06/T08 | Product + Operations: SLO/RPO/RTO and cost acceptance | Subject-bound dependency budgets, site-loss/restore/lease drills, exact indicators and owner-approved commitments. |
| T10 | Suite-owned T07 track and accepted suite transfer contract | Distribution + Security: offline bootstrap and recovery | Fresh-user trust setup, no-network installation, tamper/replay/rollback/clock/key-loss drills, portable complete bundle. |
| T11 | T01–T10 as relevant | Release + capability maintainers | Exact mode/platform/BOM gate evidence; all accepted mature-v1 modes and required gates current, no prototype substituted for qualification. |

## X1 — Local transaction and unknown-effect experiment

Executed 2026-09-26 using Python 3.14.0, SQLite 3.51.0, Darwin arm64,
`/Users/jamesryancooper/.pyenv/versions/3.14.0/bin/python3`, from workspace root.
The script used a temporary directory and two SQLite files, no network or
services. Temporary files were removed on completion. Retained non-Git script
and JSON result are under `projects/plectarium/local/architecture-decision-pass/`.

Reproduction from `/Users/jamesryancooper/Projects/plectarium`:

```sh
python3 -B projects/plectarium/local/architecture-decision-pass/recovery_probe.py
```

SHA-256 of script:
`3c28ea257297de7038c403d349f1139121466c415aa80cb21460f0952c229320`.
SHA-256 of retained JSON result:
`1cf415620c8d9ed610af51f48ed6b2481a16ef9a04ee70afe8033a7bc3071427`.

| Assertion executed | Observed value | Supported claim |
|---|---|---|
| Explicit journal mode query | `delete` | No WAL behavior tested. |
| Exception before job/outbox transaction commit | `jobs=0`, `outbox=0` | In this model, abort did not leave half a transaction. |
| Duplicate queue delivery | 2 deliveries, 1 applied control event | Unique event key suppresses duplicate control application. |
| Stale / current / repeated CAS finalization | 0 / 1 / 0 writes | A current token permits one modeled terminal write. |
| Simulated downstream effect then lost report, blind retry | 2 effects, 0 durable success reports | Control/report failure does not imply no external effect. |
| Same calls with downstream unique operation key | 1 effect | A cooperating downstream idempotency boundary can suppress repeated effects. |

All script assertions passed (exit 0). The prototype uses exceptions and
separate local transactions to model failure boundaries; it does not kill a
process, cut power, contact a real tool or show real network partition
behavior. It is neither a throughput benchmark nor security, storage
durability, product, tenant-isolation or deployment qualification. In
particular, its unpatched ambient SQLite must not be cited as production WAL
evidence. This negative/counterexample evidence is sufficient to reject blind
retry and to prefer a transactional outbox over non-atomic publication; it
does not by itself establish PostgreSQL performance or choose a cloud vendor.

### Exact X1 script

The durable copy below reproduces the model if the local evidence directory is
not carried into another checkout. Save it as `recovery_probe.py` and run it
with Python 3.11+; record the actual interpreter/SQLite versions.

```python
"""Small control-state model; no product, network, crypto, or durability claim."""
import json
import platform
import sqlite3
import tempfile
from pathlib import Path


def run():
    with tempfile.TemporaryDirectory(prefix="plectarium-recovery-") as root:
        db = sqlite3.connect(Path(root) / "control.db")
        journal_mode = db.execute("PRAGMA journal_mode").fetchone()[0]
        assert journal_mode == "delete"
        db.executescript("""
          CREATE TABLE jobs(id INTEGER PRIMARY KEY, tenant TEXT, request TEXT,
                            fence INTEGER, terminal TEXT);
          CREATE TABLE outbox(id INTEGER PRIMARY KEY, job INTEGER);
          CREATE TABLE applied(id INTEGER PRIMARY KEY, job INTEGER);
        """)
        try:
            with db:
                db.execute("INSERT INTO jobs VALUES(1,'t1','digest',1,NULL)")
                db.execute("INSERT INTO outbox VALUES(1,1)")
                raise RuntimeError("failure before transaction commit")
        except RuntimeError:
            pass
        atomic_abort = [db.execute("SELECT count(*) FROM " + t).fetchone()[0]
                        for t in ("jobs", "outbox")]
        assert atomic_abort == [0, 0]
        with db:
            db.execute("INSERT INTO jobs VALUES(1,'t1','digest',1,NULL)")
            db.execute("INSERT INTO outbox VALUES(1,1)")
        deliveries = 2  # committed delivery, then lost acknowledgement
        for _ in range(deliveries):
            with db:
                db.execute("INSERT OR IGNORE INTO applied VALUES(1,1)")
        applied = db.execute("SELECT count(*) FROM applied").fetchone()[0]
        assert applied == 1
        with db:
            db.execute("UPDATE jobs SET fence=2 WHERE id=1")
            stale = db.execute("UPDATE jobs SET terminal='success' "
                               "WHERE id=1 AND fence=1 AND terminal IS NULL").rowcount
            current = db.execute("UPDATE jobs SET terminal='success' "
                                 "WHERE id=1 AND fence=2 AND terminal IS NULL").rowcount
            duplicate = db.execute("UPDATE jobs SET terminal='success' "
                                   "WHERE id=1 AND fence=2 AND terminal IS NULL").rowcount
        assert (stale, current, duplicate) == (0, 1, 0)

        # Separate database models a tool's effects: it cannot join our commit.
        effect = sqlite3.connect(Path(root) / "effect.db")
        effect.executescript("CREATE TABLE effects(id INTEGER PRIMARY KEY, op TEXT);")
        durable_reports = 0
        for _ in range(2):  # both calls succeed, both reports are lost
            with effect:
                effect.execute("INSERT INTO effects(op) VALUES('same-operation')")
        unsafe_count = effect.execute("SELECT count(*) FROM effects").fetchone()[0]
        assert unsafe_count == 2 and durable_reports == 0
        with effect:
            effect.execute("DELETE FROM effects")
            effect.execute("CREATE UNIQUE INDEX effect_op ON effects(op)")
        for _ in range(2):
            with effect:
                effect.execute("INSERT OR IGNORE INTO effects(op) VALUES('same-operation')")
        idempotent_count = effect.execute("SELECT count(*) FROM effects").fetchone()[0]
        assert idempotent_count == 1
        db.close()
        effect.close()
        return {
            "python": platform.python_version(), "sqlite": sqlite3.sqlite_version,
            "journal_mode": journal_mode,
            "atomic_abort_job_outbox_rows": atomic_abort,
            "delivered_messages": deliveries, "applied_control_events": applied,
            "terminal_writes_stale_current_duplicate": [stale, current, duplicate],
            "blind_retry_external_effects": unsafe_count,
            "durable_success_reports": durable_reports,
            "downstream_unique_operation_effects": idempotent_count,
            "claim": "simulation assertions only; not crash durability, load, tenant or product qualification"
        }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
```

## Primary-source ledger

Machine-readable source metadata is in
[technology-sources.json](technology-sources.json). All web sources were read
2026-09-26; changing `current`/`latest` URLs describe retrieved documentation,
not dependency pins. Each source supports only its stated narrow facts.
Local normative sources establish requirements; the option choices and
numeric test objectives are engineering judgments. No prices, procurement,
legal decisions, customer requirements, cryptographic certification or naming
availability were inferred from this research.
