# Requirements reconstructed from outcomes

This verification starts from the operator's outcomes, rather than treating an
accepted decision or the earlier passing checks as proof. The coordinating lead
authored the prior design; three fresh reviewers independently examine workflows,
technologies and the complete question/adoption set. Their reports and concrete
counterexamples support the assurance conclusion. No reviewer supplies external
owner approval or implementation qualification.

## Mandatory outcomes and minimum mechanisms

| Requirement | Minimum responsibility implied by the outcome | Choices not implied by it |
|---|---|---|
| R1 — Independent specialist utility | A separately distributable engine/interface, explicit prerequisites and effects, inspectable native result/completion and diagnostics that survive suite absence | A separate graphical app, identical languages, a hosted account, mandatory suite installer or registry service |
| R2 — Reliable narrow composition | Exact producer/contract/subject/context bindings; verified durable references; consumer-owned compatibility and derivation; preserved source meaning and limits | One domain schema, in-process engines, synchronous coupled releases or a family runtime |
| R3 — Coherent optional coordination | Shared suite application rules and attributable workflow/approval/job/result views; explicit actor selection and authorization of steps | Autonomous goal selection, suite interpretation of domain conflicts, automatic merge/release or a universal workflow language |
| R4 — Bounded authority | An independently enforced admission and confinement boundary for every executable phase, including discovery/planning; exact identity/scope, least privilege and revocation/expiry rules | Trust in a program's permission declaration, a digest as authority, or the assumption that a signed runner always tells the truth |
| R5 — Truthful evidence | Separate execution, external effect, reporting, capability completion, integrity, authenticity, applicability, compatibility, freshness and availability facts | A single success flag, a favorable domain conclusion inferred from process exit, or unknown converted to absence |
| R6 — Recoverable durable work | Atomic authoritative transitions, persistent deduplication and artifact-reference invariants, explicit uncertainty, recovery authority that cannot be recreated merely by restoring old bytes | Exactly-once arbitrary effects, global transactions across every tool, or backup restoration as restoration of current permission |
| R7 — Independent evolution | Exact version/profile admission, producer-owned semantics, explicit migration/deprecation and safe rollback; evidence before standardization/extraction | Every old/new combination supported, automatic consumer pin updates, common source generated from a first implementation |
| R8 — Practical delivery | An executable milestone dependency slice, explicit support/qualification gates, workload and cost assumptions, reversible technology choices and tested no-account/offline operation | A preferred language/database by familiarity, peak rate as typical cost, unmeasured SLOs, or all deployment infrastructure before the first local checkpoint |

These requirements follow from the current operator outcomes and the governing
family/suite charters and invariants. Existing all-five-mode mature-v1 commitments
are retained. Static inspection, approved execution and release/pilot admission
are different claims. A design requirement states what must be achieved, not that
the present implementation does it.

## Responsibility and state model

| Boundary | Owner / authoritative state | Input → output and safe downstream assumption | Failure visibility and recovery |
|---|---|---|---|
| Distribution → installed capability | Capability release owner; admitted artifact/manifest/dependency lock | Explicit installed bytes and prerequisites → exact local identity; a name/tag alone proves nothing | Missing/incompatible/untrusted distribution is diagnostic; explicit install/update/rollback, no hidden fetch |
| Static discovery → executable inspection | Suite catalog or direct operator; admitted manifest and separate invocation authority | Untrusted static metadata → bounded description; dynamic confirmation requires independent authorization/confinement | Conflicting identity or unavailable safe profile refuses executable inspection; absence remains visible |
| Subject intake → plan generation | Subject/requirement owner and capability; immutable request/context; host owns invocation rights | Exact bytes/configuration/scope → capability-authored plan; unapproved requested effects are not executable rights | Planning needs its own restricted admission, resource bounds and diagnostics; a plan cannot authorize its own creation |
| Plan → approval → start | Human/policy/host authority; approval version, plan digest and lease/start admission | Immutable plan plus actual permissions → exact bounded invocation | Expired/revoked/stale/unknown authority cannot be silently refreshed; show the actual mode's knowledge/freshness limits |
| Runner → capability → underlying tools | Runner/OS/provider enforce; capability owns domain plan/interpretation | Exact artifact, inputs, confinement and narrowed credentials → observations/effects | Bad tool/runner is adversarial; quarantine untrusted reports, revoke/reconcile/contain using independent controls; do not claim protection against an untrusted privileged host |
| Native result → suite catalog | Producer owns admissible canonical result; consumer owns verification/applicability; suite owns publication/reference state | Bound bytes and evidence → independently assessed metadata and durable reference | Reject known secrets/malicious objects from ordinary durable paths; no verified reference to missing/purged bytes; admissible sanitization has a new identity |
| Results → domain interpretation | Capability consumer or human; exact evidence/claim mappings and policy | Compatible evidence → attributable derived assessment with source limitations | Stale/partial/conflicting/missing inputs remain explicit; no unlabelled suite consensus or invented evidence |
| Workflow → more work/downstream action | Human or separately authorized harness | Proposed evidence need/conclusion → independently authorized new task/plan, if any | Proposal is not authority; denied/unknown policy stops new effects |
| Live state → backup/restore/update | Operations plus authority/trust/data owners; recovery generation, revocation/replay/deletion state and exact active locks | Old durable bytes → historical evidence first; only explicit reconciliation can restore current operation | Detect/reject stale tokens, nonces and deleted-data resurrection; unknown external effects remain unknown; upgrades retain old evidence and active contract bindings |
| Export → disconnected use → import | Exporting authority and importing consumer, each with own trust/policy | Exact approved bundle and admitted verification material → bounded offline execution or inspection | Missing trusted time, roots, dependencies or sufficiently current policy refuses the dependent action; network absence does not fabricate revocation knowledge |

This table defines proof obligations and highlights boundaries to audit. Detailed
findings determine which obligations the prior architecture specified adequately
and which need correction. It is not an implemented wire format or a new family
schema. New fields/protocols remain subject to their owning change control.

## Removal tests

| Removed dependency | Function that should remain | Legitimate limitation |
|---|---|---|
| Plectarium | Install/admit capability independently, plan/run allowed operations, inspect/export native result and diagnose failure | Suite scheduling, tenant administration, shared search and coordinated presentation disappear |
| Hosted account/network | Fully provisioned offline operations and historical inspection | Operations needing live provider data cannot claim current observation or fresh remote revocation knowledge |
| Package registry | Already admitted complete installation and offline verification/update media | New unavailable artifacts cannot be resolved or installed; report missing dependency, never run a different version |
| Optional specialist/provider | Each remaining engine within its declared scope; supplied compatible prior evidence can be consumed | Required upstream proof or provider coverage remains missing/partial; an aggregator cannot synthesize another specialist's conclusion |
| External harness | A direct operator supplies explicit local authority and inputs | Harness task/approval/deployment workflow disappears; capabilities do not silently replace its governance |

The requirement is standalone usefulness within scope, not absence of all inputs,
tools, dependencies or authority checks. A pure display/export operation need not
require current execution authority; it still requires data-access permission and
honest historical trust/applicability status.

## Review standard

For every claim, distinguish a coherent requirement from an enforceable mechanism,
an implemented mechanism from a tested one, and a bounded test from supported
operational qualification. A missing product implementation already disclosed by
the design is not itself a design defect. A required property with no assigned
state, owner, enforcement point or viable recovery protocol is a design finding.
Passing an example constructed from the same assumed rule is weaker than a
counterexample that distinguishes the chosen mechanism from an alternative.
