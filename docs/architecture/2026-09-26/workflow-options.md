# Workflow, authority, and compatibility decisions

> **Independent verification update:** read this design with
> [DEC-0008 corrections](verification/design-corrections.md) and the
> [prioritized verification handoff](verification/follow-up.md). Original
> pre-correction bytes are preserved in verification/history. Design adoption
> remains separate from implementation and qualification.

Date: 2026-09-26. Scope: A01–A06 and Plectarium OQ-001/OQ-008, with
scenario inputs for A07–A10 and family questions FQ-001–FQ-004/FQ-007/FQ-008.
This is supporting analysis for the decision pass. The owning decision records
and coverage register determine adoption status; this document does not itself
promote a family contract, support matrix, capability release, or public name.

## Governing baseline and evidence limits

The accepted target is an optional modular Plectarium control plane around
independent, out-of-process capability engines. Plectarium owns discovery,
exact compatibility/BOM assertions, plan review, scheduling, runner leases,
tenant policy enforcement, and projections of immutable results. It owns no
domain conclusion. The family owns narrow contracts and invariants; each
capability owns its engine, payload, interfaces, releases, and domain meaning;
humans or external harnesses own project policy and downstream authority.

This reaffirms PLEC-001–020 and suite ADR-001–006, rather than reopening their
outer shape. PLEC-021/ADR-007 and DEC-0003/0004 adopt only the internal offline
Python contract library; they select neither the full application stack nor a
public interface. Its structural receipts do not establish cross-record
semantics, authority, or runtime enforcement. See [suite architecture](../../../plectarium-product-build-packet-v1/ARCHITECTURE.md),
[invariants](../../../plectarium-product-build-packet-v1/spec/invariants.md),
[contract foundation](../../contract-foundation.md), and source ledger
[workflow-sources.json](workflow-sources.json).

The accepted roadmap fixes three distinct milestones:

| Milestone | Meaning | What it does not establish |
| --- | --- | --- |
| S2 minimum complete control plane | One exact real capability from discovery through plan, approval, lease, execution, durable result, and recovery cases | A composed workflow, finished UX, supported deployment matrix, or mature release |
| First useful composed workflow in S3 | A maintainer can review one exact change using independently produced specialist evidence and attributable conformance | A general release authority or support for every capability |
| S5 mature v1 | All required release gates, exact supported BOM, cohesive interfaces, and local/hosted/private/customer-controlled/air-gapped semantic equivalence | No gate disappears because the S2/S3 pilot was useful |

The current inspected state is heterogeneous and changing independently:

| Repository | Directly inspected evidence | Bounded observation |
| --- | --- | --- |
| Plectarium | `src/plectarium_contracts/contracts.py`, contract guide, current state | Internal structural contract foundation; no operating suite workflow |
| Verity | `src/`, current state, charter and repository identity specification | Foundation work; canonical audit/complete bundle path is a target, not demonstrated here |
| Titra | `titra/`, `tests/test_execution.py`, `tests/test_bundle.py`, milestone guide/current state | A bounded local Python/unittest path exists; macOS profile and aggregate quota/distribution limitations remain; suite parity is untested |
| Ortha | current state, charter, subject/import specifications, packet fixtures | Product foundation/skeleton work; no conformance-engine interoperability proof |
| Genea | current state, subject/freshness specifications | Synthetic CORE/discovery milestone; graph/adapters and released results remain incomplete |
| Sibyl | current state, architecture/import specifications, packet fixtures | Design/foundation only; no implemented aggregator or supported producer interoperability |

Read Titra test source as implementation inspection, not tests executed in this
pass. Ortha, Genea, Sibyl, suite, and family packet fixtures are contract or
semantic examples, not released artifacts. Sibling files were read only; no
source imports, implementation edits, pin upgrades, or sibling tests occurred.

Important qualification: Sibyl's accepted producer profiles distinguish
Verity's `legacy_pre_family_1_2`/`legacy_bundle_coordinate`, Titra and Ortha's
`pre_v3_packet_specific` references, and later `v3_qualified` producers. A
matching `$id`, filename, version label, or even schema bytes is insufficient
to prove equal semantics. These profiles require consumer qualification. The
current suite's pinned family schema ingestion cannot silently accept every
existing producer as natively conformant. A suite adapter may verify and wrap
a legacy producer through an explicitly qualified profile while preserving
its original bytes and actual provenance. It must not fabricate a family
result-reference or claim the producer originally emitted one. Implementing
that alternate ingestion profile requires suite change control before use.
Ortha's current import specification rejects unnamespaced legacy inputs even
though it identifies Verity as a potential producer. Therefore a future
Verity-to-Ortha edge additionally needs an Ortha-owned, reviewed profile or
successor import contract; Sibyl's legacy support design cannot grant Ortha
that behavior. Until then, Verity can remain an independently displayed
result beside Titra/Ortha; it cannot count as consumed conformance evidence.

## Three representative scenarios

All suite paths below are **design scenarios**, not implemented demonstrations.
The exact fixture sources are real local files and are listed in the ledger.
Placeholder identities such as `source-A` label scenario relationships; they
are not claimed hashes, versions, or release coordinates.

### SC1 — Independent operation and paired suite invocation

A developer installs a Titra distribution and its explicitly selected test
runtime from verified local artifacts. No Plectarium account, AI, external
harness, or network is needed. The subject is a disposable source tree with
an explicit claim and selected unittest cases. Titra's real
`tests/helpers.py:request_for` captures subject identity, scope, obligations,
workload, profile and limits. Its `test_complete_contradiction_and_partial_contradiction`
and `test_missing_or_skipped_never_support` provide concrete acceptance
examples: a completed assertion can contradict a claim; adding a required
missing check must not make the evidence complete or supportive.

| Step | Direct use | Equivalent suite path and invariant |
| --- | --- | --- |
| Discover/install | Inspect static manifest and explicit runtime requirements; choose exact artifact; installation is a separate authorized operation | Catalog only resolves verified metadata; it cannot run product code or silently install a dependency |
| Request | Developer fixes source content, claim, test selection, scope, tool/config/profile, budgets and accepted effect limits | Tenant/principal/job routing is added around the same semantic inputs; ambient user home, PATH, working directory and credentials cannot replace explicit inputs |
| Plan/review | Capability produces an immutable plan; developer accepts its exact digest and bounded effects | Plectarium shows the capability plan, records the authoritative actor/policy and permission subset, and rechecks the binding at lease issuance |
| Execute | Titra owns adapter invocation and evidence interpretation under the selected tested isolation profile | Runner invokes the same exact CLI/artifact out of process, passes accepted permissions and input bytes; unsupported equivalent isolation must refuse or qualify the run |
| Result | Capability writes its native checksummed bundle, completion, claim conclusion and raw evidence references | Suite preserves native content and reports job state separately from capability completion; capability-owned verification remains available independently |
| Inspect/troubleshoot | Native inspect/doctor and documented diagnostics identify missing tools, denied resources and corrupt bundles; no automatic installation | Suite links to native diagnostics and adds queue/lease/upload correlation; an export enables standalone inspection without suite availability |
| Next action | Developer or CI uses the evidence under its own policy | No finding, completed job, passing assertion or suite button grants merge/publication authority |

Executable discovery and plan generation first use the separately admitted and
confined bootstrap envelope in VNV-01/ADR-008. A request or the plan it will
produce cannot authorize that invocation; later specialist execution still
requires its own immutable capability-authored plan approval.

The paired suite test must run with equivalent **effective** environments and
permission enforcement, not merely identical declared booleans. Denying a
required test yields an honest partial/failed result; running with a different
Python version is a changed semantic input, not a parity failure. Differences
in tenant IDs, job IDs, queue delay, process IDs, timestamps, transport location
and signature context are attributable operational facts. They cannot be
erased to manufacture byte equality.

The same acceptance pattern applies to a qualified Verity distribution for
the S2 checkpoint: exact Git commit/tree/overlay scope, offline read-only audit
plan, bounded output writes, complete result path, and explicit unsupported
provider limits. No current Verity public CLI availability is assumed.

### SC2 — First useful composition: review one exact source change

The user is a maintainer reviewing a candidate change before merge or release
preparation. The task is to connect source findings, explicit behavioral
verification, and declared requirement coverage for the **same** frozen
subject. The useful outcome is an inspectable evidence package with missing
work and contradictions visible, sufficient for the maintainer to decide what
to do next. It is neither an automatically approved change nor a universal
quality score.

1. The maintainer supplies an exact source snapshot (commit/tree plus any
   staged/dirty/untracked overlay manifest), base revision if comparing a
   change, selected requirement/ADR corpus and supplied precedence graph,
   claims, configuration/dependency locks, intended environments/workloads,
   scopes and exclusion reasons. The workflow record references immutable
   copies; the branch name is display information only.
2. The maintainer selects the bounded workflow template. Plectarium resolves
   exact Verity, Titra and Ortha coordinates and qualified producer/import
   profiles from an assessed catalog/BOM. Unknown combinations are not
   silently selected. Verity audits source without project execution; Titra
   plans the explicitly selected proof mechanisms. They may run in parallel
   only where their frozen inputs and isolation make them independent.
3. Each capability authors its plan. Read-only analysis does not authorize
   Titra test execution: the latter needs its own effective profile and exact
   approval. Plectarium coordinates the declared graph and approved jobs; it
   does not create claims or requirements from a source finding automatically.
4. The runner rechecks subject/configuration/profile and plan identities.
   Changing a tool version, relevant subject bytes or permissions before
   execution requires a new plan. Each engine retains its result, completion,
   evidence classes, provenance and limitations.
5. Ortha's plan binds the exact corpus/authority declarations and verified
   immutable upstream results. Its qualified adapters preserve native Verity
   findings and Titra claim conclusions before Ortha derives its own typed
   traceability and conformance assessments. The Verity edge is conditional on
   Ortha's explicit legacy-profile adoption described above; no current import
   conformance is claimed. A Titra assertion passing for a
   narrow workload cannot satisfy a broader requirement by suite inference.
6. Plectarium renders the three owned conclusions and their applicability
   side by side, with lineage to bytes and raw evidence. Verity saying "no
   validated finding in analyzed scope" and Titra contradicting a supplied
   claim is not necessarily a contradiction: they answer different questions.
   A genuine incompatible observation or authority-source conflict remains
   explicit; the responsible capability accounts for it and a human supplies
   missing policy or accepts risk through an external authority channel.
7. Missing proof produces a proposed next request, never automatic permission.
   The maintainer may choose another scoped Titra/Verity operation, supply a
   corrected corpus, or stop. Changed inputs produce a new plan/result graph;
   historical bytes and prior limitations remain available.
8. Merge, issue creation, remediation, release and deployment are separate
   human/CI/harness decisions. A release owner may later supply exact built
   artifacts, policy and upstream set to **Sibyl**, which owns release-criterion
   aggregation. Sibyl does not dispatch upstream work. Its integration is a
   later qualified workflow extension, not a prerequisite or claimed feature
   of this initial composition.

Real specification fixtures stress this trace: Ortha
`imported-partial.valid.json`, `imported-stale.valid.json`,
`imported-incompatible.valid.json`, `imported-subject-mismatch.invalid.json`,
`authority-graph-cycle.invalid.json` and `imported-provenance-loss.invalid.json`;
Sibyl `imports/invalid-candidate-mismatch.json`,
`criteria/invalid-satisfied-stale.json` and
`completion/invalid-complete-missing.json`. The suite must not treat the
packet-valid shape of any one fixture as interoperability proof.

### SC3 — Offline transfer, changing versions and uncertain effects

An operator exports SC1/SC2 work to a disconnected, customer-controlled
runner. The transfer contains the exact request/plan/approval/profile,
distribution and contract locks, supplied input bytes and references,
tenant/site binding, nonce, validity and replay data. Its installation media
also contains required diagnostics and artifact verification tools. The
offline installation has a local principal/trust root and no hosted account
requirement. Expired, untrusted, incompatible, incomplete or replayed bundles
are refused with attributable diagnostics; no network fallback repairs them.

The disconnected side verifies approval and selected profile before running.
An independently upgraded capability is not a substitution for the locked
artifact. If only that new artifact is available, the operator must obtain a
new supported plan/BOM or remain blocked; a mutable `latest` tag is insufficient.
Return import verifies bytes, identity, authority binding, completion and
provenance while retaining distinct signer trust and freshness states.

Failure branches:

| Failure | Required behavior and ownership |
| --- | --- |
| Source commit is unchanged but dirty file/configuration/requirement changes | Producer/consumer subject match fails or creates a different evaluation; do not reuse by branch/commit label alone |
| Result arrives for old subject after a new workflow revision | Retain as historical evidence for its own subject; do not attach it as current satisfied evidence |
| Partial or missing upload | Store/quarantine incomplete bytes; no verified canonical result until all required bytes and provenance resolve |
| Scope excludes required environment or a required upstream result is missing | Consumer reports the missing evidence and qualified completion; no `not_applicable` or pass default |
| Offline clock/revocation evidence is insufficient | Preserve unknown freshness/trust and follow the declared profile's fail-closed or explicitly limited policy; never invent current status |
| Cancellation request arrives while a capability is finalizing | Record intent, then actual process/effect/result facts; a raced complete result may be valid; do not equate request with stopped process |
| An authorized disposable test/probe writes to its permitted external fixture, then acknowledgement/result upload is lost | Outcome is uncertain. Reconcile using provider evidence or a stable downstream operation ID; no blind retry. Runner fencing protects control-state writes but cannot undo an already accepted external effect |
| Lease expires while old process survives | Contain/reconcile old process and effects. Quarantine late uploads. A new attempt cannot make stale downstream credentials/operation effects safe by itself |

The external-effect case is a **design-only counterexample** for a capability
operation whose exact profile explicitly permits that fixture effect. It does
not authorize a test run, production write, or an action-capable family member
in this pass. Current Titra fixture behavior is more restricted. The accepted
no-downstream-action invariant remains intact: controlled work inside a
reviewed verification plan is distinct from a conclusion triggering a later
deployment. A08 and the technology analysis own the recovery choice and
synthetic fault-model evidence. Any new effect-outcome field or state needs a
versioned schema change; the current job/family completion enums are not
silently extended here.

<a id="A01"></a>
## A01 — Choose the first complete user workflow

**Existing answer / remaining issue.** The suite already promises the
discovery→plan→approval→execution→results journey; it has no chosen initial
user task or composed path. Mandatory constraints are independent capability
value, attributable domain ownership, bounded execution, truthful incomplete
evidence and an attainable vertical milestone. Criteria are useful user
outcome, composition coverage, permission complexity, implementation/fixture
availability and fit with the accepted dependency order.

| Eligible option | Benefits | Costs and uncertainties | Selection |
| --- | --- | --- | --- |
| Verity audit alone through a catalog/result viewer | Focused maintainer value; offline/read-only starting profile; simplest complete control-plane path | Does not exercise independent producer-to-consumer semantics; Verity public artifact is not yet qualified | Use for S2; insufficient as first composed workflow |
| Titra-to-Ortha narrower conformance preview | Relates behavioral evidence to supplied requirements with one fewer import edge | Requires actual Ortha and qualified Titra imports; omits independent code-audit evidence | Credible earlier preview for an explicitly narrower scope; does not replace full SC2 |
| Exact-change review using Verity, Titra and Ortha | Connects source findings, behavioral claims and declared requirements; directly exercises the first three domains required to challenge shared contracts; can operate locally | Requires real producer adapters, explicit test sandboxing, supplied requirements and a deliberate conformance workflow | **Preferred first useful composition (SC2)** |
| Release-wide assurance across specialists and Sibyl from the outset | High-value release-owner synthesis, provenance and policy exercise | More input populations, artifact/build binding, sensitive environments and unfinished producer/aggregator support; excessive prerequisites for the first useful composition | Stage later; still a target use case and necessary envelope/aggregation evidence |

**Selected answer.** Retain SC2 as the selected complete review target when all three evidence
scopes are requested, beginning with the one-capability S2 checkpoint. A narrower
Titra-to-Ortha preview may be useful earlier without claiming full SC2 coverage. This selection follows the target and
family evidence order, not whichever scaffold happens to have a CLI today.
Family order is not proof of user benefit. VNV-07 compares the manual baseline
and narrower preview and specifies a correctness/manual-reconciliation/coordination-
step falsification criterion; no user improvement has been measured.
Plectarium adds coherent review, repeated input binding, explicit permissions,
job recovery and a unified evidence view. The maintainers retain useful direct
operations at every step.

**Disposition:** recommend **Provisional** workflow/milestone adoption; the
product choice is reversible and no implemented support is claimed.
**Owner:** Plectarium Product/Application Services with the three capability
maintainers. **Evidence/limitations:** accepted charters and roadmap; SC1 real
Titra source examples and SC2 packet fixtures; no user study or suite runtime.
**Acceptance:** one qualified Verity vertical path and all S2 failure cases;
then an exact SC2 input packet completes through three real engines, with
direct/suite parity and subject/permission mismatch tests, and a maintainer can
trace an assessment to source evidence without an unowned conclusion.
**Next action:** implement the S1 prerequisites, qualify the first producer,
then build SC2 under separate capability/suite tasks. Measure user effort
(commands, manual result matching, approval comprehension, time to locate a
gap) against the direct workflow; numeric improvement is not claimed now.
**Reconsider:** observed users cannot supply requirements, the review outcome
is not useful, or another concrete workflow meets the same invariants with
materially stronger evidence; do not substitute merely to hide missing gates.

<a id="A02"></a>
## A02 — Preserve independent and suite behavior

**Existing answer / remaining issue.** Family INV-001/004/013 and suite
PLEC-003/007/015/018 already require one engine and equivalent authority.
The missing detail is what is held equivalent and how installation,
completion, provenance and support are assessed.

| Option | Benefits | Costs / eligibility | Selection |
| --- | --- | --- | --- |
| Suite implements its own normalized evaluator or a special hosted engine | Tightly controlled product UX and potential shared execution | Redefines domain meaning and makes suite behavior authoritative; violates ownership and one-engine constraints | Ineligible |
| Same capability distribution, with thin qualified adapters and paired semantic-conformance tests | Preserves direct value, enables offline reproduction and isolates transport faults | Needs explicit environment/permission equivalence, native diagnostics and per-producer tests | **Preferred; supplements accepted architecture** |
| Require identical full bundle bytes for independent reruns | Simple comparison rule for deterministic inputs | Timestamps, process/environment observations and stochastic or runtime evidence can legitimately differ; encourages false provenance | Reject as universal rule; require identical bytes when transporting the *same* result |

The equivalence key is exact engine/distribution and semantic contracts,
subject/content/configuration/dependency identities, requested/effective
scope, tool/data versions, environment/workload/seed when material, accepted
plan semantics and effectively enforced permissions. A mode that cannot
provide the promised profile is unsupported for that operation or produces
the capability-defined limitation; it cannot silently fall back.

For deterministic paths, compare capability-owned semantic projections and
specified stable content identity; for runtime/nondeterministic paths, compare
the declared evidence/claim/completion invariants and preserve observed
variation. An admissible native bundle transported to Plectarium must retain
its original bytes/digests; secret-bearing input is excluded as described below. A rerun is a new observation unless the producer
defines otherwise. Never strip limitations, environment provenance or denied
work merely to make parity pass.

Capability installers and documentation must support explicit local/CI
installation, version selection, rollback and diagnostics without a suite
account. Suite onboarding may present exact capability-owner installation
instructions and inspect the operator-supplied artifact; installation remains
an explicit operator/distribution workflow, not a suite package-manager role.
A request, plan or `doctor` cannot install/update tools secretly. Export must
include native bundles, schema/producer coordinates, attributable diagnostics
and permitted raw evidence so inspection survives loss of Plectarium. Redact
nonsecret tenant-restricted details in policy-authorized projections, which cite
the original and redaction basis. Producers must minimize/redact secret values
before writing canonical evidence or signing it. Known secret-bearing raw output
or native bundles fail normal ingestion, durable catalog storage and export;
view-only masking is insufficient. Record a secret-free incident and initiate
credential response through separately authorized channels. If an admissible
sanitation can be produced, it is a new attributable content identity, never an
in-place rewrite or silent retention of leaked original bytes. Byte preservation
applies to admissible evidence; nonsecret sensitive evidence remains tenant- and
retention-policy restricted. Test injected secrets in raw tool output and native
bundles, asserting their absence from canonical storage, logs, indexes, exports
and backups. This is a test obligation, not a claim that arbitrary secret detection
is complete.

**Legitimate differences:** presentation, search/indexes, auth actor records,
tenant/job/attempt IDs, queue/lease timing, scheduler overhead, transfer storage,
approval/audit metadata and mode-specific signer/trust records. These are
declared additions, not domain reinterpretation. Account or network absence
must not affect an otherwise fully provisioned offline-capable operation.
**Disposition:** **Accepted** for existing one-engine/authority rules;
**Provisional** for the detailed qualification profile until real paired runs.
**Owner:** capabilities own engine/semantic comparator; suite owns adapters,
transport and parity harness; release owners own supported profiles.
**Example/failure:** SC1 contradiction versus missing check; direct lacks a
required provider while hosted has it, so equal outcome is not expected and
both display their real coverage. **Acceptance:** standalone install/run/
inspect/doctor, no-account/no-network tests, paired success/denial/partial/
corruption tests per supported mode; schema and result bytes preserved in
transit. **Next/reconsider:** add these tests to every supported-coordinate
qualification; revisit normalization rules when a real producer reveals a
material unmodelled environmental difference, not by weakening domain truth.

<a id="A03"></a>
## A03 — Assign orchestration, interpretation and downstream authority

**Existing answer / remaining issue.** The accepted separation excludes
suite-owned conclusions and result-based authorization. It leaves workflow
selection and responses to evidence gaps insufficiently concrete.

| Option | Advantages | Disadvantages / constraint | Selection |
| --- | --- | --- | --- |
| Manual commands only | Maximally explicit; simplest runtime | Leaves repeatable coordination and coherent review to each user; underdelivers optional suite value | Retain as first-class fallback |
| User-selected versioned workflow graph, executed by Plectarium under exact per-step plans/approvals | Makes dependencies, missing inputs, effects and provenance reviewable; independent capabilities and external harnesses remain replaceable | Requires workflow version/input binding and careful material-change handling | **Preferred** |
| Suite autonomous planner interprets findings and runs whatever it deems necessary | May reduce interaction | Hidden domain interpretation and permission expansion are ineligible; an advisory draft planner would still need the same exact review path | No autonomous authority; advisory suggestions may be later optional UX |

| Actor | Owns | Does not obtain from this workflow |
| --- | --- | --- |
| Human/project policy owner | Intended task, supplied policy/requirements, workflow selection, authority-source precedence, risk acceptance and consequential downstream approval | No ability to rewrite a producer's historical result |
| Plectarium | Versioned coordination recipe, exact inputs/dependencies, scheduling/recovery, policy enforcement and evidence presentation | Domain conclusions, arbitrary next steps, permission from a result |
| Capability | Its plan, specialist execution, evidence interpretation, native conclusion/completion; consumer-owned typed transformations and conflicts | Project precedence, waived requirements, upstream orchestration or action approval |
| External harness / CI | Its explicit trust/project policy, permitted orchestration and downstream lifecycle | Broader rights simply by using a different transport |
| AI helper | Attributable optional suggestions and draft requests | Engine authority, credential access or hidden execution |

A workflow selection authorizes neither all future plans nor broad effect
classes. Exact material plans must bind inputs/permissions before execution.
An external policy may approve an already bounded exact plan without a new
human click; its scope, issuer and decision evidence must remain explicit.
New evidence that changes the next plan's scope, provider or effects requires
the normal new-plan path. Human risk acceptance and exceptions are externally
authored, separately scoped records; they do not repair missing evidence.

**Disposition:** **Accepted** ownership reaffirmation; **Provisional** explicit
workflow-graph coordination design. **Owner:** suite workflow module; capability
maintainers for meanings; human/harness for policies and action authority.
**Example/failure:** SC2 shows a Titra claim contradiction while Ortha lacks a
required obligation mapping. Plectarium may offer scoped next requests, but
cannot average the outcomes into "ready" or run a browser probe automatically.
**Acceptance:** unauthorized edges never dispatch; approving one step cannot
approve changed inputs or downstream effects; gap/conflict/exception tests
retain actor and producer identities; standalone and externally coordinated
recipes remain possible. **Next:** implement inspectable bounded workflow
records after S1 plans/policy/results, then SC2; no universal workflow DSL or
family policy language now. **Reconsider:** evidence from real conditional
workflows requires more expressive recipes; security review must preserve
bounded authority before adoption.

<a id="A04"></a>
## A04 — Bind results and handle imperfect evidence

**Existing answer / remaining issue.** Exact coordinates, immutable results
and producer freshness are accepted; cross-domain applicability requires more
than schema validation or a branch/commit string. Family schemas are still
provisional and cannot be expanded by the suite to invent a common ontology.

| Option | Advantages | Disadvantages / constraint | Selection |
| --- | --- | --- | --- |
| Match by repository plus commit, latest timestamp, or a universal TTL | Cheap indexing and few comparisons | Misses dirty content/configurations, artifacts, workload, policy and scope; stale or mismatched evidence can be mislabeled usable | Ineligible for consequential reuse |
| Universal canonical domain subject model shared by every capability | Uniform queries and fewer mappings if complete | Forces domain meanings into a premature shared model; high evolution and migration cost | Reject until diverse implementations demonstrate a genuinely common slice |
| Minimal immutable workflow bindings plus producer-native subject/scope and consumer-owned compatibility assessment | Preserves domain specificity and attribution while making comparison explicit | Requires qualification and recorded unknowns; more metadata than branch labels | **Preferred** |

The suite workflow context references content identities for source commit/
tree/overlay, relevant build artifact/variant/provenance, configuration and
dependency locks, specification corpus/authority graph, environment/workload,
scope/exclusions, selected tools/data and upstream set. Only applicable
dimensions are required by the concrete operation; unknown material values
are limitations. These are linked immutable input records, not a new
universal capability payload. Each producer retains its native subject;
Ortha/Sibyl own the semantic mapping needed for their derived conclusion.

At plan creation, lease start and result ingestion, suite-owned generic checks
verify exact expected input/coordinate/plan/profile bindings. A consumer's
versioned assessor determines whether evidence covers its particular
obligation. No implicit scope superset rule, empty-field wildcard or newer-
is-better rule is allowed. Original bytes stay immutable; applicability and
trust/freshness reassessments are attributable successor/annotation records.

| Condition | Required result handling |
| --- | --- |
| Exact compatible inputs/scope and current producer policy | Eligible for the consumer's actual evidence rule, not automatically favorable |
| Partial scope / incomplete producer work | Preserve source completion and excluded/failed/denied nodes; required gaps constrain consumer completion |
| Stale | Preserve bytes and source freshness basis; exclude from current required evidence or explicitly qualify allowed reuse; never refresh timestamps |
| Conflicting observations | Preserve supporting/contradicting refs, scope/applicability and declared resolution rule; unresolved material contradiction prevents a false satisfied claim |
| Missing required result or unknown applicability | Explicit missing/unknown evidence; cannot become `not_applicable`, pass or complete by omission |
| Corrupt, wrong subject, unsupported semantics or unknown schema | Reject/quarantine for normal consumption; optionally retain authorized unusable context with reason; do not coerce or rewrite |
| New revision/policy/transform | New evaluation identity and plan/result lineage; no mutation of prior conclusion |

**Disposition:** **Accepted** exactness/preservation reaffirmation;
**Provisional** workflow binding and qualification profile. **Owner:** suite
result/compatibility modules for generic bindings, producer for identity and
freshness, consuming capability for meaning, family for shared schema changes.
**Example/failure:** SC2+SC3; a clean `source-A` result cannot cover dirty
`source-A+overlay`, and a Titra Linux-only result cannot prove an Ortha macOS
obligation. **Acceptance:** positive exact match plus the concrete Ortha/Sibyl
negative cases above, scope subset/superset, configuration-only changes,
same-schema/different-semantics, unchanged-commit/changed-overlay, unknown clock
and stale trust tests. **Next:** implement suite semantic binding checks and
qualified consumer tests without modifying family pins; send proven common
gaps to family change control. **Reconsider:** real interoperable evidence
shows a smaller sufficient common binding; avoid adding speculative fields.

<a id="A05"></a>
## A05 — Evolve capabilities and family contracts independently

**Existing answer / remaining issue.** Independent lifecycle, immutable family
pins and exact suite BOM are accepted. A concrete support/migration policy must
account for provisional schemas and different producer generations.

| Option | Advantages | Costs / constraint | Selection |
| --- | --- | --- | --- |
| Family-wide lockstep versions/releases | One apparent compatibility axis | Couples independent product delivery; blocks or forces consumer upgrades; tuple still cannot prove semantics | Reject |
| Automatically consume latest compatible-looking schema/version | Low manual administration | Provisional contracts and independently changed semantics invalidate the inference; breaks reproducibility | Reject |
| Exact qualified producer/consumer/profile combinations with independent releases and explicit upgrades | Preserves independent lifecycle, replayable results and bounded support promises | Compatibility matrix, retained readers/fixtures, migrations and support ownership cost | **Preferred; reaffirms PLEC-004/005/014** |

Version separately: family contract; producer application; manifest/request/
plan/result payload; consumer transform; runner protocol/profile; suite API/
events/storage and BOM. A version number is an input to assessment, not proof.
Additive fields are compatible only when readers preserve permitted unknown
data and no required interpretation changes. A stable-looking schema shape
with changed completion/evidence meaning is a semantic breaking change.
Provisional v0 consumers lock exact bytes and qualification evidence; they
must not extrapolate stability from the `v0` name.

The suite support assertion lists exact artifacts, contract/profile digests,
platform/mode, operation, constraints, producer/consumer adapters, evidence,
owner and validity/reassessment trigger. Unlisted or expired evidence is
unknown; withdrawal prevents new selection under the affected policy while
historical records remain attributable. Independent direct use outside the
suite matrix is possible and makes no suite support promise.

Upgrades run new conformance fixtures and paired semantic tests against old
and new subjects before an explicit successor BOM/lock is adopted. Transform
old results by deriving a new attributed artifact linked to the original;
never rewrite source bytes or silently remove limitations. Retain the readers
and verification assets required by supported historical BOMs. Each producer's
own compatibility promise also applies—for example Verity's target current/
previous-major bundle reading within its defined support window. This pass
does not impose an unsupported family-wide number of months or simultaneous
versions.

Deprecation records identify affected coordinates, reason, replacement,
migration, supported window, owner and withdrawal condition before removing
ordinary support; urgent security withdrawal is explicit. Rollback selects a
previous qualified BOM/engine/profile snapshot and verifies state compatibility,
revocation and trust first. Database/event/schema changes need reversible
migration or a declared backup/restore path; rollback never resurrects stale
leases, revoked credentials or an unsafe artifact merely because it is old.

**Disposition:** **Accepted** ownership/pin/BOM reaffirmation;
**Provisional** detailed qualification/migration operating policy pending real
upgrade exercises. **Owner:** suite release/compatibility with each capability
maintainer; family owns only its contract evolution. **Example/failure:** a
new Ortha payload with identical field names but changed applicability rules
requires a new consumer qualification; a rollback restores old output readers
without downgrading a persisted result silently. **Acceptance:** adjacent
release upgrade/rollback, family-pin migration, revoked artifact, stored-result
readability and conflicting schema-identity tests. **Next:** implement matrix
and fixtures before adopting supported coordinates; capability-specific
deprecation durations require owner workload/support evidence. **Reconsider:**
measured matrix cost becomes unsustainable; narrow promised combinations
explicitly instead of collapsing independent releases.

<a id="A06"></a>
## A06 — Require evidence before stabilization or shared code extraction

**Existing answer / remaining issue.** INV-015 and PLEC-019 already prohibit a
premature universal runtime/SDK. FQ-001/002/008 identify missing diverse
implementation evidence. The suite must not mistake its early internal
contract library or similar generated packets for that evidence.

| Option | Advantages | Costs / constraint | Selection |
| --- | --- | --- | --- |
| Stabilize/extract from one reference implementation or three similar packets | Fast shared code and uniform interfaces | Repeats UCA-specific assumptions and bypasses explicit real-implementation/review gates | Ineligible |
| Keep every schema/runtime permanently independent | Maximum freedom and no central abstraction risk | Repeated proven contract mechanics and eventual interoperability burden; ignores valid extraction once demonstrated | Useful interim discipline, not a permanent prohibition |
| Separate evidence gates for contract stability and a later narrow code extraction | Allows genuine interoperability to stabilize without prescribing runtime or domain model | Requires implementation matrices, migration cases and ownership evidence | **Preferred** |

The family decision pass owns the exact stabilization acceptance record.
Minimum evidence must include implemented Verity/UCA, Titra and Ortha behavior
at the production integration maturity required by FQ-001, plus two non-UCA
bundle implementations and at least one real aggregator consumer for FQ-002.
Each common field needs evidence of independent need, meaning, absence/
unknown handling, security effect and consumer use. Exercise CLI/CI and
suite/harness parity, offline installation, material effects and denial,
partial/conflicting/stale results, version changes and migration. Additional
producers are needed when those domains do not exercise a proposed common
claim. Three is a floor for diversity, not a vote or proof by count.

Distinguish a family requirement (producer/subject identity, explicit effects,
truthful completion, preserved provenance) from a reference convention
(command spelling, UCA finding model, evidence-class extension, internal
serialization, test framework, implementation language, directory layout or
one storage backend). Stabilize only the narrow field set whose meanings and
consumer needs survive those differences; allow capability-specific payloads
and loss-aware qualified adapters.

Code extraction has a separate burden after stable repeated behavior exists:
show duplicated defect-prone mechanics in independent implementations,
candidate API boundaries, measured maintenance/dependency costs, portability
and offline/no-hidden-effects conformance, compatibility/migration/rollback,
failure isolation, named maintainers and architecture/security review. Compare
shared conformance fixtures/docs, a narrow optional library and a universal
runtime. Prefer fixtures/docs until code reuse demonstrably reduces total
cost. If a library is justified, constrain it to exact tested mechanics and
keep independent implementations valid; a central policy engine or domain
object model remains ineligible. Do not require an SDK to claim family
conformance.

**Disposition:** **Accepted** no-premature-extraction rule;
**Deferred for evidence** for actual v1 stabilization or SDK/runtime
extraction. Evidence-plan adoption must not be reported as contract stability.
**Owner:** family Architecture/Evidence/Security Leads and producer/consumer
maintainers; suite supplies real consumer evidence. **Example/failure:**
Sibyl's heterogeneous producer profiles are direct evidence that equal schema
IDs are insufficient; Titra completion and Ortha conformance remain distinct.
**Acceptance:** field-level producer/consumer evidence matrix, satisfied named
FQ evidence thresholds, reviewed migration and accepted family ADR before
promotion; later optional-library benchmark/evolution/maintenance evidence
before extraction. **Next:** execute SC1/SC2, record disagreements and losses,
and submit a family stabilization proposal only after every applicable gate
is met. A real Ortha import/aggregation implementation can supply the early
aggregator experiment; Sibyl remains the later primary release-assurance
experiment, without becoming an invented prerequisite for every family field.
**Reconsider:** concrete recurring failures/costs justify a narrow shared
mechanism; convenience or conformity alone do not.

<a id="OQ-001"></a>
## OQ-001 — Public package, binary and protocol names

**Existing answer / remaining issue.** Product identity `Plectarium`, exact
family/capability coordinates and internal `plectarium_contracts` are already
established. Public executable/package/image/protocol names are not. No name
must imply that capabilities require the suite or that a registry locator is
canonical identity.

| Option | Benefits | Costs / uncertainty | Selection |
| --- | --- | --- | --- |
| `plectarium` user-facing binary; owner-scoped distribution names appropriate to each ecosystem; retain explicit descriptive capability IDs | Matches established brand, readable support instructions; registry and executable namespaces stay separate | Registry ownership/availability and clean-host install tests still needed | **Preferred public naming direction** |
| Short alias such as `plec` for binary and universal package key | Less typing | New alias, more collision ambiguity and documentation/routing burden; no demonstrated usability need | Reject as default; no extra alias now |
| Force every capability into `plectarium-<name>` public binaries and one suite package | Recognizable umbrella installation | Implies coupling, adds migration burden and overrides capability-owner naming; optional suite distributions cannot replace independent ones | Reject as family mandate |

Keep `plectarium_contracts` private/internal per DEC-0003; choose neither its
public packaging nor a universal implementation language from that name.
Propose `plectarium` as the eventual suite binary. For public registries, use a
verified owner scope where supported and explicit ownership review where
unscoped; artifact selection remains digest-based. Continue versioned
`plectarium.*` logical schema/protocol identifiers internally. Current
`schemas.plectarium.invalid` IDs are offline identifiers, not a claim of a
registered/public schema service. Introducing resolvable public schema URIs
requires controlled-domain evidence and explicit alias/migration rules; it
must not make validation fetch schemas implicitly.

**Dated primary-source observations (2026-09-26):** public exact-name HTTP
reads returned 404 for [PyPI](https://pypi.org/pypi/plectarium/json),
[npm](https://registry.npmjs.org/plectarium), and
[crates.io](https://crates.io/api/v1/crates/plectarium). That reports only an
absent public package record at those endpoints and time, **not** reservation,
publisher ownership, trademark clearance, future availability, an absent
command collision on a user's machine, or permission to publish. A separate
web search returned no indexed results and adds no availability proof.
[PyPA normalization](https://packaging.python.org/en/latest/specifications/name-normalization/)
requires normalized comparisons, so underscore/dot/hyphen variants are not
independent collision checks. [npm scopes](https://docs.npmjs.com/cli/v11/using-npm/scope/)
tie package publication to a user/organization scope; no desired organization
ownership was verified here. HTTP reads created no registry accounts or
packages.

**Disposition:** **Proposed** public names; **Accepted** retention of existing
internal IDs. **Owner:** Product and Interface Owners, with Distribution Owner
for concrete registries. **Acceptance:** select required distribution channels,
verify normalized names and controlled namespace ownership, run clean-host
install/PATH/help/upgrade/uninstall/rollback and independent-capability routing
tests on supported platforms, review migration aliases and publish only under
separate authority. **Example/failure:** an unrelated existing `plectarium`
binary earlier on PATH must be detected by identity/version/digest checks,
not trusted by spelling. **Next:** complete that exact collision/usability/
migration review when distribution formats exist; no speculative registration
now. **Reconsider:** collision or confusing UX requires a new public alias
without changing established brand, family ID or historical result identity.

<a id="OQ-008"></a>
## OQ-008 — Initial supported suite BOM

**Existing answer / remaining issue.** Plectarium owns the support promise;
the fixture `suite-bom.valid.json` explicitly has `unknown`/
`unassessed` and says it makes no support claim. Its repeated hexadecimal
digests and `1.0.0` labels are examples, not releasable coordinates.

| Option | Benefits | Costs / constraint | Selection |
| --- | --- | --- | --- |
| Publish nominal 1.0.0 coordinates for all packet capabilities | Looks complete; simple catalog | Fabricates implementation/conformance and weakens exactness; ineligible |
| Advertise independent current checkouts as supported | Convenient development environment | Dirty/local code, packet pins and scaffold fixtures are not distribution or cross-mode qualification | Ineligible for release BOM; may be labeled experimental development inputs |
| Empty/unassessed supported matrix now; staged exact coordinate admission after qualification | Truthful, reproducible and compatible with independent delivery | No immediate suite support claim; explicit integration work required | **Preferred interim and release process** |

Keep the supported set empty until a real artifact passes qualified tests.
Choose **candidate admission order** Verity for S2; Verity/Titra/Ortha for SC2;
Sibyl and relevant specialist producers for later release workflows. This is
priority, not a promise of versions or support. Native family ingestion and
qualified legacy-profile ingestion must be differentiated. A producer update
never upgrades the suite BOM automatically.

**Disposition:** **Accepted** truthful empty/unassessed interim policy;
**Deferred for evidence** for the first exact supported release BOM.
**Owner:** suite Release Owner with each admitted capability maintainer.
**Acceptance:** each entry identifies immutable distribution/version/platform,
contract/manifest/profile digests and supported operations/modes; reproduced
standalone install and result inspection; direct/suite parity, subject/scope/
permission adversarial cases, input/result import qualification, upgrade/
rollback and relevant mode/release gates; owner-reviewed evidence and explicit
limitations/reassessment. An S2 development record cannot satisfy S5 all-mode
and mature-release gates. **Example/failure:** a Titra packet-valid reference
cannot substitute for a tested native bundle profile in an otherwise valid
suite coordinate. **Next:** build a release-owned qualification manifest and
admit the first actual artifact only after its tests; leave unsupported
combinations unknown. **Reconsider:** qualification fails or expires, an
artifact is revoked, or the intended workflow/mode changes; withdraw or narrow
the exact support record rather than relabeling evidence.

## Dependency-ordered handoff

These are bounded follow-up work items for integration into the lead backlog,
not authority to implement or publish now.

| Work item | Owner | Depends on | Completion evidence |
| --- | --- | --- | --- |
| WF-01: adopt workflow, actor and binding decisions | Plectarium architecture/product | This analysis and governing review | Owning decision links, explicit provisional/accepted limits, question routing |
| WF-02: close S1 security/catalog/plan/result/compatibility semantics | Plectarium owning modules | Accepted S1 graph; WF-01 requirements | Semantic and adversarial tests distinct from schema validation |
| WF-03: qualify producer ingestion profiles, including legacy distinctions | Suite compatibility + producer/consumer maintainers | WF-02 and actual producer artifacts; owner-approved suite/Ortha successor import profiles where current rules exclude legacy input | Exact schemas/artifacts, no fabricated namespace, preserved bytes/meaning, positive and negative imports |
| WF-04: prove independent distribution and paired invocation | Capability interface/distribution + suite runner | WF-03; safe runner profile | Offline/account-free install, native inspect/doctor, real direct/suite comparisons including denial and changed environment |
| WF-05: close Verity S2 vertical checkpoint | Plectarium application/runner/results + Verity | WF-02–04 and qualified Verity operation | Plan approval, execution, verified bundle; denial/cancel/duplicate/timeout/upload/orphan cases |
| WF-06: deliver SC2 composed review | Plectarium experience + Verity/Titra/Ortha | WF-05; real Titra/Ortha engines/imports | User can trace native findings/claims/assessments to exact inputs; conflicts/gaps cannot be hidden or authorize action |
| WF-07: exercise upgrades, offline transfer and failure reconciliation | Suite release/operations/security | WF-03–06; A08/A09 contracts | SC3 offline restore/replay/subject/version/effect tests; no unknown schema or outcome coerced to success |
| WF-08: qualify Sibyl and further specialists against exact policy/candidate | Sibyl + suite release + producer maintainers | WF-03/04 and independent domain implementations | Two non-UCA producers and real aggregator preserve source truth/freshness with exact transformations |
| WF-09: submit family common-field/stabilization evidence | Family leads + first producers/consumer | WF-04/06 plus actual aggregator and FQ-specific requirements; WF-08 adds release evidence | Field-level matrix, conflicts/losses, migration/security review; no SDK promotion by default |
| WF-10: resolve naming and first supported BOM | Suite Product/Interface/Release Owners | Actual distributions, WF-04/07, required release gates | Collision/ownership/usability review; real exact qualified support entries; separate publication authority |

This bounded investigation executed no capability product test or end-to-end
suite workflow. It inspected actual implementations/fixtures, read the named
governing sources, performed the explicitly described public registry/docs
reads, and validated this local source ledger. Execution and release
qualification remain the handoff above. The lead's final checks and review
records own integrated repository validation.
