---
{
  "schema_version": "harness.decision.v1",
  "id": "DEC-0008",
  "status": "accepted",
  "previous_status": "proposed",
  "title": "Complete admission and recovery responsibilities; separate owner gates",
  "created_at": "2026-09-26",
  "authority_source": "Current operator independent verification request authorizes finding-justified local design corrections and successor records; no broad implementation, shared-contract promotion, external or production effect.",
  "supersedes": "DEC-0006",
  "successor": null
}
---

## Limited successor and evidence

This is a limited successor to DEC-0006: it corrects the missing bootstrap and
recovery responsibilities and the overextended family-signing prerequisite for
suite-owned objects. All other authority, immutable plan, at-least-once,
independent-capability, mode, security and qualification commitments remain.
DEC-0005's selected workflow and DEC-0007's provisional technologies are
reaffirmed with the additional comparisons and acceptance obligations below;
they are not silently replaced. Family DEC-0007..0009 and every family pilot,
stabilization, host and owner gate remain unchanged.

Fresh reviewers not involved in the original design found seven substantive
issues, with concrete traces and disposable counterexamples. The detailed
problem/options/evidence/owner/acceptance/reconsideration are in
[design-corrections](../../docs/architecture/2026-09-26/verification/design-corrections.md),
VW/VT/VA reports and the verification findings register. The coordinating lead
was an original author; review independence is not an owner approval or product
assurance. Earlier library/structural tests do not prove these new protocols.

## Compared options and selected corrections

| Responsibility | Credible alternatives and choice |
|---|---|
| Planning bootstrap | Trusted planning code is inconsistent with the suite threat model; suite-authored domain plans violate ownership. Select independently admitted and confined fixed planning/doctor invocation before the capability-authored execution plan. |
| Idempotency retention | Forever retention is an unsupported privacy default; purged-key absence cannot mean never executed. Select bounded verifiable admission horizons plus sufficient deduplication identity, with refusal when no guarantee remains. |
| Restore authority | Incrementing a restored epoch can collide. Select independent current authority/high-water for continuity, or explicitly authorized fresh-generation reset that all enforcers admit; otherwise refuse operational recovery. Current deletion/revocation facts need their own independent source. |
| Artifact publication | Transactional small-blob storage is credible; age-only collection is insufficient. For selected separate stores, adopt publication reservations and deletion claims serialized through the same authoritative metadata, exact object generations and truthful purge. |
| Signing gate ownership | One family-wide signing adoption for every object creates hidden coupling. Select separate suite update/approval/transfer, capability-result and actual host-integration tracks; standard primitives do not merge authority. |
| Local milestone | Building all server adapters first is possible but unnecessary. Adopt explicit L0-L5 local S2 dependencies/exit evidence; preserve all later five-mode/S4/S5 obligations. |
| Initial workflow | Compare Titra→Ortha preview and manual CLI against the selected full Verity/Titra→Ortha target. Retain the target when all three evidence scopes are requested; allow narrower explicitly scoped preview and test coordination value rather than infer it from family sequence. |

## Adopted design scope and withheld wire/qualification claims

Adopt the responsibility allocations, refusal invariants, corrected dependency
ownership and verification handoff. Planning admission is a separately inspected,
caller/policy-authorized bootstrap invocation; it cannot grant its output plan
execution rights. Actual semantics are made explicit in packet ADR-008 and
request/runner guidance without adding a family permission or shared engine.

Suite update/release/approval/transfer formats need their own Security/Distribution/
Policy review and the OQ-007 accepted transfer-contract prerequisite. Family
FQ-005 real CI/Octon evidence remains required for shared producer-result signing
policy, and FQ-010 pilots for claimed host providers. Those gates do not become
prerequisites for unrelated suite-owned objects. Wrappers never forge producer
signatures or change original signed bytes.

Operational profiles must specify start ordering, revocation knowledge/latency,
expiry enforcement and partition refusal. Offline use cannot know later remote
revocation, and human permission cannot prove an earlier unknown effect absent.
A new trust generation alone cannot stop a surviving process, revoke an external
credential or restore a lost purge/restriction record.

No new wire schema, token, cryptographic format or provider support is adopted
here. Planning admission, recovery-generation binding, horizon/tombstone and
publication contracts must be accepted with positive/adverse fixtures and any
version/migration effects before their implementation may claim the property.
Existing structural library receipts remain structural. OQ-004/OQ-007 stay
Proposed; A07/OQ-003/A10 stay bounded provisional; no disposition is promoted
because a model passed. No immutable consumer pin is upgraded.

## Acceptance, consequences and reconsideration

VP-01..VP-08 define owner, dependencies and executable closure criteria. The
new responsibilities add state and qualification work; they avoid hidden ambient
planning rights, replay/resurrection after restore, missing published evidence
and unnecessary host/server dependencies. The cost is explicit recovery and
retention coordination and a stricter refused/unknown experience where facts
cannot be established.

Reconsider a mechanism when an actual provider cannot enforce its assumption,
privacy policy cannot retain minimal admission/restriction facts, workflow pilots
show no coordination benefit, or measured packaging/resource/staffing costs favor
another provisional technology. Never weaken independence, evidence or authority
by silently treating an unavailable prerequisite as true. Use a successor for
material changes and keep historical evidence/active locks interpretable.
