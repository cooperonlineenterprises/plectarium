---
{
  "schema_version": "harness.review.v1",
  "id": "REV-0014",
  "title": "Fresh independent first-principles architecture verification",
  "task": "TASK-0007",
  "review_mode": "fresh_independent_subagent_technical_review",
  "status": "closed",
  "recorded_at": "2026-09-26"
}
---

## Scope and independence

Fresh reviewers vnv_workflow, vnv_technology and vnv_adoption did not author the
prior architecture pass. The coordinating lead authored it and managed integration.
Reviewers reconstructed requirements and challenged boundary assumptions, rather
than relying on original author consensus or prior test summaries. This record
supplies technical review evidence only, not human/owner/legal/pilot approval.

## Findings and rechecks

VW-01 planning admission and VW-02 deduplication/retention were corrected and
rechecked against the two invocation classes, exact fixed-envelope bindings and
horizon enforcement including outstanding/offline grants. VT-01 rollback authority
and VT-02 publication/GC were corrected and rechecked, including separate current
privacy facts and explicit prohibition of uncoordinated provider lifecycle deletion.
VA-01 signing ownership, VA-02 local S2 slice and VA-03 nearest workflow comparison
were corrected and rechecked across live decisions, analyses, backlog and register.
There are three P1 and four P2 design findings, all closed at the design level.
Actual protocol/implementation/qualification work remains in VP-01..08.

The final technology clarification distinguishes blocking new grants, outstanding
presigned/credential access, actual byte/backup deletion and external copies. Access
expiry is not deletion; a tombstone alone is not completed purge. No new wire enum
was adopted. The reviewer considered this a qualification clarification, not an
additional defect.

Final integrated adoption review confirmed all 30 original IDs and dispositions,
all independent-audit routes, all 12 archived source hashes and the unchanged
DEC-0006 body. Suite DEC-0008/ADR-008 is the authorized limited successor; family
DEC-0007..0009 meanings/gates are reaffirmed. No qualification was promoted.

## Evidence limits

Fresh process-kill and deterministic recovery/publication experiments are recorded
in technology-review.md, with exact code/results and declared limits. They do not
prove real runner isolation, power-loss/remote-store durability, cryptography,
production access, user benefit, whole-suite conformance or all-mode support.
Final registered checks and post-closeout integrity are separate evidence.
The snapshot below is the current reviewed design before administrative validation
closure; later record/README/check-result additions are identified by final
project-local verification receipts.

```json
{
  ".agent/decisions/DEC-0008-admission-recovery-and-owner-gates.md": "474a90f6a866746b845a313e5508b84f68697dc601019c7e08c8a09b7ff8faa2",
  "docs/architecture/2026-09-26/verification/README.md": "f2b53835ecefefc566d0ab6f0e1724a14207fdd67edf0e32567d3fdbf27d6eb5",
  "docs/architecture/2026-09-26/verification/assurance-report.md": "3c0e4d58b7a14c4c43081b09a644dde58136339fbe2a60175284ba6013156608",
  "docs/architecture/2026-09-26/verification/design-corrections.md": "ba0113cfca9849a7a93974da0ead3943fd1cfae3e29992c0fb4e737c889533e1",
  "docs/architecture/2026-09-26/verification/findings-register.json": "7918d7acd7bb9a5caac53a83ffb74e34272d4d5bd8e0c6fe10e39db43cccba82",
  "docs/architecture/2026-09-26/verification/findings.md": "2c1ab36894fb167fdb871d5284db4c17a09e160a5575bb32d4ab2675d1968524",
  "docs/architecture/2026-09-26/verification/follow-up.md": "1c973cc4dc06dcb2a230f2575f029a8b242ff82c55e3e308431551de32882107",
  "docs/architecture/2026-09-26/verification/requirements-and-boundaries.md": "9d2ef9975f535aba121d3b90d963e0094fc94e3c602bf18be1afb0c0378124cc",
  "docs/architecture/2026-09-26/verification/reviewed-inputs.json": "9138def1f7fabc0b0be2728c6712a16dc96aa627c1586be274ceb7ea6ac23e56",
  "docs/architecture/2026-09-26/verification/technology-review.md": "a4f93179f2391182516d13e861d9fd812791518be041f9b30c84995ebe101ec3",
  "docs/architecture/2026-09-26/verification/workflow-review.md": "eec3745e84383db169abebabce512e73745cfd179534c46f89d9527f7bbc2c9e",
  "plectarium-product-build-packet-v1/design/adr/ADR-008.md": "70e349c38db8117552f5c89277ca62dbad578a30077d479957f73358d059d4e8"
}
```
