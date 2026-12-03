# Governing baseline for the architecture decision pass

Observed 2026-09-26. This is the source and precedence record for suite
TASK-0006 and family TASK-0015. It describes evidence and adopted intent; it
does not grant execution, release or external authority.

## Scope and ownership

The pass covers twelve FQ questions in the family packet, eight OQ questions
in the suite packet, and the user's A01–A10: thirty questions in total.
The suite's `question-register.json` is the single navigational register;
substantive decisions stay in the repository that owns them. Family references
in this documentation are local navigation, not an upgrade to a consumed pin.

| Owner | Governing source | Consequence |
|---|---|---|
| User/platform | Current architecture-pass request and tool constraints | Research, local design adoption and bounded distinguishing experiments; no broad implementation, publishing, deployment or production changes |
| Family | FAMILY-CHARTER, family-invariants, shared provisional contracts and change control | Independent specialists, one semantic engine, explicit effects, preserved evidence and separately owned contracts |
| Suite | CHARTER, product invariants, normative specifications, accepted ADRs and release criteria | Coherent experience and optional coordination; no domain conclusions or shared engines |
| Capabilities | Each repository's charter, invariants, accepted decisions and fresh implementation evidence | Own domain engines, interfaces, evidence, releases and support claims |
| External human/harness | Accepted invocation and downstream authority channel | Selects/approves consequential work and acts on evidence; neither a result nor this pass grants permission |

The family and suite root AGENTS, START_HERE, policy, context, current state,
validators, accepted decisions, canonical dossier and packet authority/change
control were read. The owning repositories were clean at initial inspection:

- Family HEAD: `f6e9541356100084b51cb16ada36b8f530cc07d6`.
- Suite HEAD: `47181c370ebfd4fcd47177f169d192910c49fd32`.
- Initial schema/pin/accepted-decision/source digests were saved under each
  project home's non-Git `local/architecture-decision-pass/baseline.json`.
- Subsequent unrelated or capability implementation work is outside this pass.

## Accepted intent retained

| Existing decision | Reaffirmed answer and remaining issue |
|---|---|
| Family ADR-001/002/003 | Standalone, harness-neutral products and one engine across interfaces. Adoption here specifies parity evidence; it does not reopen the product boundary. |
| Family ADR-004/006/007/008 | Evidence is not authority; durable results and explicit plans; constrained specialist tools. New analysis makes failure/enforcement traces concrete. |
| Family ADR-009/010/011/012 | Provisional lifecycle, no premature framework, Verity as a reference rather than universal model, thin harness consumers. Required implementation evidence remains missing. |
| Family ADR-013, DEC-0002 through DEC-0004 | Immutable family consumption and separate owners; no-promotion/SDK deferral remains controlling. DEC-0003/4 change sequencing/locks only. |
| Suite DEC-0002 and packet ADR-001/002 | Suite boundary, exact namespaced identity and immutable family pin. No automatic pin upgrade. |
| Suite ADR-003 | One modular control plane; out-of-process specialists. Extraction requires observed isolation/scaling/ownership benefit. |
| Suite ADR-004/005 | Plan-bound approval, fenced attempts, truthful distributed state, immutable result dimensions and exact suite BOM. |
| Suite ADR-006 | Equivalent local, hosted, private-runner, customer-controlled and air-gapped modes; end-to-end tenant isolation and opaque credential references. |
| Suite DEC-0003/4 and ADR-007 | Bounded internal Python schema/identity library, exact format support, explicitly non-JCS canonical encoding. This does not select every future service language. |

Earlier ADR alternatives were checked against these unchanged constraints.
Generic rejection of harness embedding or universal frameworks remains valid;
the new option analyses supply the missing workflow, operational and technology
comparisons. No accepted decision's meaning is silently edited.

## Stages and claim boundaries

S0 validates constitution and pins. S1 implements foundational contracts.
S2 proves one complete capability path and adverse outcomes. S3 adds coherent
interfaces and deployment modes. S4 hardens operations/security. S5 is mature v1.
The first useful composed workflow is a staged product outcome, not a substitute
for S2 or a relaxation of S5. All five mature-v1 modes remain target commitments.

The suite currently contains an internal structural contract/identity library,
not runtime authorization, tenant enforcement, catalog ingestion, jobs, runners
or a supported suite release. Existing test receipts support only their exact
library scope. Current capability availability is uneven; fixtures and skeletons
are useful design inputs but do not populate a supported suite BOM.

## Source conflicts and resolution

1. Older README/setup and packet release-status prose says product code is
   absent. Fresh suite source and DEC-0003/4 establish the bounded library;
   neither observation establishes later control-plane behavior.
2. The family roadmap calls Verity an established reference implementation.
   Current Verity owner state shows foundational development. The roadmap
   remains intended sequence; it cannot satisfy production-integration gates.
3. Ortha's compact state says no implementation, while direct source inspection
   finds a minimal CLI/skeleton with an unavailable analysis path. Count only
   the observed skeleton, never production conformance.
4. Conceptual family-envelope fields exceed the v0 schema's required fields.
   A valid v0 object is not proof of all desired semantic bindings. Consumers
   need explicit capability/profile checks; a stronger wire contract requires
   owning change control, not an undocumented schema edit.
5. Producers use different historical schema/reference profiles. Identical
   short schema IDs or similar documents do not imply semantic compatibility.
   Verified consumer-owned transformations must preserve original producer bytes.
6. Family context/dossier still contains historical setup/publication constraints.
   Current user authority supplies this bounded design scope; earlier external
   grants remain consumed. This pass grants no external mutation authority.

The suite continues to consume family commit
`0b6c476682e416bd4fb770622c56758f5a380f09`, packet 1.2.0 and the exact digests in
its source lock. Editing family question routing does not alter that lock or
upgrade any capability. All normative schema bytes and historical records are
preserved. A new wire profile, state field, stabilization or permission meaning
is a named follow-up with its required review and successor process.

## Evidence classification and adoption

- **Normative requirement:** accepted source intent; no behavior implied.
- **Direct observation:** current files/commands at a dated scope.
- **Measurement:** recorded experiment result with interpreter, workload and limits.
- **Estimate/target:** proposed planning value with sensitivity and an acceptance owner.
- **Design judgment:** selected eligible option and documented tradeoffs.
- **External decision:** cannot be supplied by agents or inferred from silence.

The register uses Accepted, Provisional, Proposed, Deferred for evidence and
External decision required. Harness decision lifecycle supports only
proposed/accepted/rejected/superseded/deprecated: an accepted harness record may
adopt a *bounded provisional direction* while its question disposition remains
Provisional. Its body explicitly excludes unapproved final commitments.
Independent technical review is evidence about the reviewed design, never legal
approval, named-owner acceptance, production qualification or contract promotion.
