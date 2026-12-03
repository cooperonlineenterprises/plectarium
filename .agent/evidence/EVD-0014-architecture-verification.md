---
{
  "schema_version": "harness.evidence.v1",
  "id": "EVD-0014",
  "title": "Independent architecture verification evidence and corrections",
  "task": "TASK-0007",
  "recorded_at": "2026-09-26",
  "subject_revision_or_fingerprint": "Pre-existing dirty source snapshot in project-local architecture-verification/baseline.json; exact modified originals archived in suite verification/history; final records identified by derived integrity and local receipt.",
  "result": "passed_bounded_design_verification_and_registered_checks",
  "fresh_until": null,
  "supersedes": null
}
---

## Executed investigation

All 30 source questions and six original records were independently assessed,
with requirements/removal/boundary traces and all 11 requested failure classes.
Seven findings (three P1, four P2) were corrected as design obligations and
independently rechecked. Suite DEC-0008/ADR-008/PLEC-022 adopts the
limited correction; no original question disposition or family gate is promoted.

The fresh suite-owned probe used Python 3.13.9, SQLite 3.51.2 on Darwin arm64,
DELETE journal, synchronous FULL/fullfsync. Five pre-commit and five acknowledged
post-commit SIGKILL cases recovered expected job/outbox pairs, all integrity checks
ok. Deterministic models reproduced stale epoch/nonce/trust/purge resurrection and
accepted-reference/absent-object races; the modeled independent-generation and
shared-ownership alternatives reject those specific counterexamples.

Probe script SHA-256: 22aac06348b612a0b5fc8d1b536080cbf4e3c5e6ca94c2b9429963f2ab0ee386.
Probe result SHA-256: 9ba958aa100022d91b5782669b9671cebd601d2da93c6957ff3b7e6288822639.
The exact code/results are embedded in the technology report and retained outside
Git under the suite project's local/architecture-verification/technology directory.
X1 was inspected and its prior hashes verified; it was not misrepresented as a
fresh product/crash/durability test. Primary-source research is cited in the new
technology report. No external mutation, dependency upgrade or service was used.

## Current validation boundary

Read-only coverage check passed 30 questions, 7 findings, 11 failure cases,
review areas, owning references, accepted correction record and historical input
hashes. After designated packet/harness refresh, all registered checks passed: 31 suite
contract tests, 10 hostile-pin tests and 15 harness tests per repository (71 total),
both packet and harness checks, extended review coverage, demo and whitespace.
No registered validation failed in this pass. Intentional unsafe model outcomes
remain preserved as finding evidence. Full commands and outputs are retained in
the owning project-local registered-checks.json. Final administrative refresh and
source preservation are separately receipted in final-verification.json outside
tracked source, avoiding recursive self-attestation.

## Non-claims

Process death at known transaction phases is not power loss or a failure during
commit. No WAL, PostgreSQL/S3, actual tool effect, crypto, sandbox, cross-tenant,
load, production/host pilot, public naming/license, user-study or supported release
qualification follows. Existing library/structural tests are separately scoped.
Current technology choices remain provisional, signing/transfer contracts proposed,
and original external licensing/data-policy decisions remain open.

## Supplemental preservation audit

Verified 33 protected schema/pin/product/release files across the two owners,
16 prior decision bodies (DEC-0006 only gains successor metadata), 307 live
local links, unchanged HEADs and the exact embedded/retained probe bytes.
An initial one-off link collector did not recognize app `file:line` syntax;
its seven false positives were reproduced and the parser corrected. All actual
file targets pass. The suite-local artifact-guard-audit.json preserves the
collector failure/correction rather than treating it as a document or product
failure. Final source checks follow these administrative evidence additions.
