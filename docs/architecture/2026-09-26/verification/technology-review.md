# Independent technology and recovery verification

Reviewed 2026-09-26 as a fresh reviewer of the preceding design pass. This is
bounded verification evidence, not adoption, implementation, release approval,
or authority to operate a service. Two high-priority **design-contract gaps**
remain: recovery state needs an authority outside the rollback domain, and
artifact publication needs coordination with collection/deletion. The selected
languages and stores do not supply either guarantee automatically.

## Scope and evidence boundary

Read repository `AGENTS.md`, live harness policy/context/current state, relevant
current-state observations, DEC-0005–0007, the architecture analyses and both
source ledgers, the question register, and the normative identity, job, queue,
runner, artifact, deployment, retention and recovery specifications. Examined
the existing contract-library boundary and the retained X1 files. The review
does not independently requalify capability implementations or every cited
workflow fixture; those belong to the other review workstreams.

The suite HEAD observed was `47181c370ebfd4fcd47177f169d192910c49fd32`.
Architecture/governance changes were already dirty or untracked. They were
preserved; the coordinating reviewer owns concurrent governance changes.
Only this report was written in the suite repository. Disposable code and its
result are confined to
`/Users/jamesryancooper/Projects/plectarium/projects/plectarium/local/architecture-verification/technology/`.
No dependencies, services, provider accounts, production data, credentials,
commits, publication or external mutations were used. Public primary-source
documentation was read through the web tool.

Severity means urgency **before relying on the design at the affected
implementation boundary**, not a claim of an exploitable shipped product.
The explicit OQ-007, privacy, SLO and release gates remain valid. Merely having
unimplemented adapters or unmeasured targets is not a finding.

## Findings

### VT-01 — P1: restore cannot establish fresh authority from the state it rolled back

**Locations.**
[technology-options.md:170](/Users/jamesryancooper/Projects/plectarium/projects/plectarium/repo/docs/architecture/2026-09-26/technology-options.md:170)
requires a new accepted epoch after restoring the control database;
[technology-options.md:723](/Users/jamesryancooper/Projects/plectarium/projects/plectarium/repo/docs/architecture/2026-09-26/technology-options.md:723)
records nonce/version state locally, and lines 728–747 require monotonic
recovery, a trust reset and replay rejection. The corresponding resolution
criterion is
[question-register.json:535](/Users/jamesryancooper/Projects/plectarium/projects/plectarium/repo/docs/architecture/2026-09-26/question-register.json:535).
Deletion recovery is also affected at
[technology-options.md:586](/Users/jamesryancooper/Projects/plectarium/projects/plectarium/repo/docs/architecture/2026-09-26/technology-options.md:586).

**Concrete counterexample.** A backup contains epoch 7, trusted metadata
version 7 and no record of nonce N. Later the live installation issues epoch
8, consumes N, accepts version 9 and purges an artifact. Restore the backup
and increment the restored epoch: it becomes 8 again. The old epoch-8 token
passes equality, N appears unused, authentic unexpired version 8 passes the
restored version floor, and the backup can restore the deleted bytes without
their later tombstone. The disposable probe below reproduces every one of
these conditions. The restored database is internally valid throughout.

The existing text correctly calls for a trust reset and refuses missing
ledgers; a **present but stale** ledger is the distinguishing case. It does
not specify the source of a non-rollback generation or what the reset must
invalidate. A fresh integer in the restored database, an atomic nonce insert,
a checksum, SQLite/PostgreSQL transactions and software-update signatures do
not provide that source. TUF compares candidate versions with persisted
trusted metadata; it is not an independent record of the latest local state
after that state has itself been restored. This is an inference from the
[TUF client update procedure](https://theupdateframework.github.io/specification/latest/#detailed-client-workflow),
not a test of a TUF implementation.

**Consequence.** A literal implementation of the listed primitives can replay
previously consumed work, reuse old authority, admit rolled-back trust, or
redisclose deleted data while passing database integrity checks. Site-loss
RPO allowing a recovery gap makes this relevant even without a malicious
operator. This gap concerns the recovery contract, not the choice of SQL
engine. Re-enrolling known runners alone does not invalidate a signed bundle
that the restored nonce ledger now treats as new.

**Smallest correction.** Refine SB-04/SB-08 with Security, Jobs/Runner and
Operations owning one explicit per-mode recovery protocol. Choose either:

- An authenticated current-generation/high-water authority that cannot roll
  back with the restored database, with denial when it cannot be established.
  Merely placing another file beside the backup is not such an authority.
- An explicitly authorized fresh trust generation on recovery, bound into
  leases, credentials, approval/execution bundles and verifier policy. Reject
  **all** prior-generation execution authority, including apparently unused
  nonces; require renewed approval for resumed work. Reconcile or expire old
  downstream grants before resuming effects. A new generation cannot revoke a
  credential that an independent provider still accepts.
- Remain unable to schedule/import execution until trustworthy current state
  is reconstructed. Historical inspection can have explicitly limited access.

Privacy/Storage must additionally restore a sufficiently current authorized
deletion/restriction ledger from outside the rollback set, or withhold restored
content from normal access/export pending reconciliation. Changing execution
keys does not undo data resurrection. Whether a given backup may retain
deleted bytes remains the external policy decision already required by OQ-005.

**Validation criterion.** Restore both a stale-but-present ledger and an older
full installation snapshot while an old runner/token and old signed bundle
still exist. Interrupt the recovery ceremony and restart. No old authority may
be accepted, no old nonce may authorize a new execution, and deleted/restricted
bytes must not become normally available. Failure to reach a surviving runner
must result in explicit refusal or expiry-based containment, not an assertion
that it was reconciled. The probe's distinct generation strings demonstrate
the needed comparison only; they do not implement secure enrollment or keys.

### VT-02 — P1: database finalization and object garbage collection lack a shared ownership transition

**Locations.**
[technology-options.md:156](/Users/jamesryancooper/Projects/plectarium/projects/plectarium/repo/docs/architecture/2026-09-26/technology-options.md:156)
specifies upload → verify → SQL CAS finalization;
[technology-options.md:442](/Users/jamesryancooper/Projects/plectarium/projects/plectarium/repo/docs/architecture/2026-09-26/technology-options.md:442)
defines staging, promotion and purge in the separate content port. The adapter
completion criteria at
[backlog.md:75](/Users/jamesryancooper/Projects/plectarium/projects/plectarium/repo/docs/architecture/2026-09-26/backlog.md:75)
cover partial writes and durability but do not name publication-versus-GC
ownership. Normative artifact availability and immutability remain controlling.

**Concrete counterexample.** Upload a complete object and verify its digest.
Before finalization commits its reference, a permitted orphan collector sees
no reference and deletes the object. The still-current attempt then wins the
job CAS and stores the accepted reference. The probe ends with one accepted
reference and no bytes. Reversing the last two actions also fails if GC acts
on a stale scan. Every SQL transaction can be atomic and every object write
conditional; neither mechanism spans the other store.

S3 conditional writes prevent specified overwrite races, but AWS explicitly
describes concurrent delete conflicts and delete-marker cases. That API does
not lock a Plectarium database reference against collection.
[AWS conditional-write semantics](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html).
Local atomic rename likewise does not prevent a later unlink by a collector.

**Consequence.** A job may be finalized with verified evidence already
unavailable, or legitimate work may be collected during a slow/paused
finalizer. Digest names, fencing and a grace-period heuristic do not prove
availability. The same problem must be handled for result graphs and
multi-object bundles, not just a single file. This is an omitted inter-store
protocol invariant, not a request for a distributed SQL transaction with S3.

**Smallest correction.** Storage/Jobs/Privacy should own a shared durable
publication/collection state machine in SB-03/SB-05. Establish object durability
before accepting a reference. Finalization must atomically acquire the right
to reference a specific immutable object generation; GC must atomically claim
an unreferenced, unreserved generation for deletion. Once GC has claimed it,
finalization must refuse/restage. Once referenced, GC must refuse except via
the explicit authorized purge lifecycle, which changes availability truthfully.
Deletion retries must remain bound to the claimed generation. Only a
coordinated collector/provider lifecycle may delete admitted bytes; independent
bucket expiration cannot bypass this protocol. An arbitrary timeout alone is
insufficient because a valid finalizer can be paused longer than it.

The model below demonstrates a minimal SQL state CAS that prevents the
counterexample in both serializations. It is not a complete protocol: actual
adapters still need object-version binding, upload reservations, multipart
recovery, expiry rules, referenced-parent handling and backup consistency.
For compact manifests/plans, putting content-addressed opaque bytes and their
references in the same transactional store is also a credible simplifying
alternative; large artifacts can retain the separate content port.

**Validation criterion.** Pause after upload and after verification; race
finalization against GC claim/deletion, including a stale GC scan, upload
reservation expiry, lost finalization acknowledgement and collector restart.
The invariant is: an accepted available reference resolves to verified durable
bytes until an authorized lifecycle transition marks it unavailable. Either
publication wins and collection refuses, or collection wins and finalization
does not acknowledge availability. Run this against both actual adapters.

## First-principles option challenge

The recommended modular control plane, local embedded store, server SQL queue
and independent capability processes survive this review as **provisional
directions**. Neither finding calls for a broker, cloud provider or language
rewrite. The following are genuine alternatives and decision discriminators,
not proof that a different stack wins.

| Decision | Credible alternative and reason to consider it | Required discriminator |
|---|---|---|
| Python application/CLI | A Go implementation of the same single suite authority can replace, rather than duplicate, Python service logic. A Python server with a small Go runner is also credible because the runner language is still open. | Clean offline package, startup/RSS, patched SQLite/crypto/TLS closure, JSON/schema identity vectors, local credential integration, actual maintainer costs. Existing Python code is migration cost, not a semantic necessity. |
| TypeScript | A service/CLI implementation can be viable if maintainers benefit from common API/schema/tooling with the UI; byte identity and policy rules still need independent vectors. | Compare total dependency/update/packaging surface and operational expertise. Browser language reuse alone does not decide the authority layer. |
| SQLite local / PostgreSQL server | PostgreSQL everywhere can simplify semantics for a customer appliance with existing database operators. SQLite remains appropriate for a single-host local application; using a shared network file is not an HA substitute. | Explicit operator capabilities, offline service administration cost and tested durability settings. Multi-process same-host use requires contention testing, not automatic rejection. |
| SQL leased work | A dedicated broker is credible for demonstrated independent delivery ownership, routing/fan-out or isolation needs. It does not remove the outbox or make external effects exactly once. | Compare sustained work/event/heartbeat load, contention, poison work, restart recovery and operator burden. Keep SQL canonical and notices expendable. |
| Separate content store | Transactional inline storage for bounded small immutable metadata can reduce cross-store races; large streamed objects still require an explicit publication protocol. | Distribution of actual object sizes, database backup amplification and VT-02 fault tests. Avoid assuming every content item must have the same physical placement. |
| Fresh VM for hostile execution | A userspace-kernel sandbox is a meaningful comparator between ordinary containers and full VMs; dedicated customer-host isolation may fit a different threat tier. | Threat-specific escape/egress/resource tests, syscall/browser compatibility and complete warm/cold cost. gVisor itself relies on host resource and network controls; its presence is not the whole sandbox. [gVisor security model](https://gvisor.dev/docs/architecture_guide/security/). |
| Identity/policy | OS-authenticated local IPC and an explicit tenant are credible offline. Organization OIDC plus suite authorization is credible multiuser. An embedded policy engine becomes useful with real organizational policy/ownership complexity. | Choose browser/native client profiles, session/token handling and membership-revocation semantics. Code/PKCE authenticates a flow; it does not itself implement current tenant permission or revoke already-issued downstream capabilities. |
| Offline updates | The existing complete-release manifest versus maintained TUF comparison is substantive. TUF is plausible for independent component releases and key roles; the simpler alternative remains plausible for an indivisible appliance. | Compare pinned verifier/rotation/recovery vectors and operator ceremony. Neither alternative supplies initial root trust, an unrollbackable local clock/ledger, current offline revocations or execution authorization. |

The `small deployment team fit` rationale in DEC-0007:25 is an **unvalidated
premise**: no staffing roster, skill inventory or maintenance budget was
provided. The observed library has 374 lines in `contracts.py` and 11 in
`__init__.py`; it is not an existing service implementation that makes other
languages infeasible. Line counts do not estimate the difficulty of correctly
reimplementing validation. A minimal comparable packaging probe before public
packaging stabilization is more informative than requiring Python to fail a
latency target before evaluating any alternative. This is a qualification
recommendation, not a finding that the conditional Python choice is wrong.

Python virtual environments depend on their base interpreter and are generally
not movable; a copied venv is not proof of a self-contained offline package.
[Python venv documentation](https://docs.python.org/3/library/venv.html).
Go's appealing distribution model must also include its selected database and
native dependencies: cgo cross-compilation requires a target C compiler when
used. A Go compile target is not proof of portable SQLite or OS isolation.
[Go cgo documentation](https://pkg.go.dev/cmd/cgo).

## Workload and cost checks

The capacity and raw-storage arithmetic in A10 is correct under its stated
assumptions. It appropriately separates a five-second synthetic admission
case, a sixty-second workload, a 10,000/day illustration and continuous 10/s.
The median-to-mean and copy/backup exclusions are explicit. These are useful
experiment inputs, not measured demand or operating budgets.

| Quantity | Check / implication | Qualification detail still required |
|---|---|---|
| 100 slots, mean 5 s | Ideal ceiling 20 capability attempts/s; 10/s requires 50 occupied slots on average. | Slot time must include VM/bootstrap, input preparation, execution, constrained cleanup and any finalization that retains a slot. |
| 100 slots, mean 60 s | Ideal ceiling 1.667 attempts/s; 1/s requires 60 occupied slots. At 600 s, ceiling is 0.167/s. | Means alone do not constrain p95 queue delay or long-tail occupancy; supply distributions, deadlines and cancellation/unknown-outcome residency. |
| SC2 fan-out | If one review runs three 60-slot-second capability attempts, 1 **workflow**/s requires 180 occupied slots; capacity is at most 0.556 workflows/s with 100 slots. | State whether admission rate and mean duration count workflows, jobs or attempts. Current 60-second arithmetic must not silently become a three-capability workflow promise. |
| Resource/profile skew | Only compatible tenant/profile/region/platform runners are eligible. 100 registered slots do not imply 100 eligible slots for every queue. | Partition arrivals, service times and active capacity by profile; test a scarce browser/private-network pool while other slots are idle. |
| 50/s for 10 s | 500 burst arrivals. Fluid overload work is roughly 300 jobs above a 20/s ceiling or 483 above a 1.667/s ceiling during the burst, before idle capacity and boundary effects. | Simulate actual initial occupancy and measure drain time. Global depth 1,000 does not defeat the per-tenant waiting limit of 100; a single-tenant burst must produce explicit rejection/backpressure. |
| 100 metadata events/job | At 10 attempts/s, 1,000 events/s before leases, heartbeats, audit, indexes, retries and object status work. | Specify online-runner fraction, polling/heartbeat cadence, event size and transaction grouping. Job/s is not database writes/s. |
| 10 MiB mean output | 10/s implies 100 MiB/s payload ingress on average. A completion burst or correlated 1 GiB outputs can dominate bandwidth and hashing/verification CPU. | Measure compressed/uncompressed sizes, native logs, source snapshots, per-object count, multipart overhead, bounded scanners, buffer concurrency and egress. |
| 10,000/day, 10 MiB, 30 days | 2.861 TiB raw; duty cycle at 10/s is about 1.16%. | The hypothetical 30 days remains a costing input, not retention authority. Apply copy/backup/replica/staging/quarantine factors and actual artifact mean. |
| Continuous 10/s | 864,000/day and 247.192 TiB raw over 30 days, 86.4 times the illustrative daily volume. | Distinguish load-test peak, paid runner occupancy, storage growth and actual daily work. Idle VM pools can cost money at low useful duty cycle. |
| Proposed 4-hour site-loss RTO | Rehydrating 2.861 TiB within four hours alone needs about 208 MiB/s; 247.192 TiB needs about 17.58 GiB/s, excluding verification/index/key recovery. | Define site-loss boundary and data-restoration scope. A surviving object replica can avoid this bulk copy, but its consistency, location and deletion state must be included. |
| Local 30-minute restore | If all 1,000 retained jobs carry a 100 MiB ordinary bundle, payload is about 97.66 GiB, requiring at least 55.56 MiB/s to copy in 30 minutes. | Include cold replacement host, install/key access, replay/deletion reconciliation and verification in the timed definition; current target explicitly starts after backup/host availability. |

No regional prices, customer willingness to pay or staffing numbers were
invented. A useful total-cost model needs measured runner slot-seconds and
idle pools, SQL and backups, retained bytes/copies, requests/egress, security
and signing operations, and installation/update/support labor. Optimizing the
control-plane language while ignoring these terms could select the wrong
system even if the HTTP benchmark passes.

### All five mode operating obligations

| Mode | Workload / operating-cost owner hypothesis to validate | Platform and failure discriminator |
|---|---|---|
| Local | User operates one host and its backup; suite distribution owners still maintain signed runtime/dependency packages, migration and key-recovery UX. Offline storage and low idle footprint matter. | macOS arm64 and Linux candidates need real clean-host and local-principal/credential tests; ordinary same-user processes are not an independent sandbox. Disk full, killed process, stolen/lost keys and complete host restore are distinct tests. |
| Hosted | Operator owns database/object reliability, worker isolation, capacity, incident response, patching and key service. A 99.5% budgeting target does not specify on-call coverage. | Linux x86-64/arm64 candidates, VM density/cold starts, zonal/site failures, DB/object restore coordination, broker/key/IdP outage and tenant skew. |
| Hosted with private runners | Operator owns hosted control service; customer owns runner hardware/network/credentials. Coordination, compatibility support and offline spool bounds add labor. | Outbound enrollment, stale versions, long partitions, local disk pressure and reconciliation of old processes. Hosted health cannot establish runner availability or kill already-issued provider grants. |
| Customer-controlled control plane | Customer must explicitly accept database/object/key/IdP/backup duties or purchase a separately defined support arrangement. No evidence currently establishes their staffing. | Same server semantics across exact supported OS/architecture and storage providers; disconnected upgrades and recovery access cannot depend on a vendor account. Managed external services and fully self-operated deployment have materially different costs. |
| Air-gapped | In-boundary operators own time/trust state, custody, backup, media import and signing/approval workflow; distributor maintains a complete patchable closure. Media and two-person ceremonies may dominate latency. | Local single-host SQLite versus multiuser PostgreSQL appliance is a separate topology choice. Offline root rotation, expired trust, clock rollback, stale full-system restore and loss of the replay ledger require explicit refusal/recovery paths. |

Keep standalone capability installation as an additional independent product
obligation; it cannot be satisfied by any of the suite's five modes. The
documented candidate support matrix has no validated native Windows claim,
and compiling/virtualizing on another host must not silently turn into one.
The no-account requirement is compatible with either language; it does not
decide runtime, key custody or user support costs.

## Guarantees that the selected components do not supply

| Requirement | What the named primitive actually bounds | Additional owner/protocol evidence |
|---|---|---|
| No acknowledged intent lost | A database transaction within configured durability and failure assumptions. | Storage/Operations must pin journal/sync/build/device assumptions. PostgreSQL asynchronous failover can lose committed changes; a site RPO and a process-crash RPO are different. [PostgreSQL replication documentation](https://www.postgresql.org/docs/current/warm-standby.html). |
| Durable object plus control acceptance | Content identity and SQL CAS address different objects. | VT-02 plus an object acknowledgement/durability contract; backups must restore the closure of accepted references or expose unavailability. |
| At-least-once queue safety | Duplicate control delivery can be deduplicated in transactional state. | Jobs/Runner still own external replay classification and receipt lookup. `SKIP LOCKED` is a queue-claim aid, not fairness or a consistent general read. [PostgreSQL SELECT documentation](https://www.postgresql.org/docs/current/sql-select.html). |
| Tenant authorization | Database row rules and object paths support enforcement, not its complete correctness. | Service checks, pooled connection context, privileged-role restrictions, cache/export/download isolation and direct-object capability behavior. |
| Immediate access removal | A short-lived object URL remains a delegated capability for its validity/credential conditions. | Identity/Storage must choose bounded revocation exposure or a rechecking proxy; changing a suite role alone does not necessarily revoke the provider credential that signed an existing URL. [AWS presigned-URL documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html). |
| Malicious project containment | VM/container/sandbox mechanisms establish specific boundaries. | Independent egress/provider/resource controls and host trust remain; neither signed input nor successful execution validates containment. |
| Fresh offline trust and no replay | Signatures authenticate specified bytes; expiry needs credible time; persisted nonce/version checks need credible state. | VT-01, independently established roots, mode-specific trust/time freshness and a recovery gate. |
| Purge without resurrection | A tombstone in the current database records deletion. | A policy-controlled ledger must survive or be reconciled after older backups are restored; ordinary object retention/replication is not enough. |
| RPO/RTO/SLO | Candidate numbers define an experiment only. | Product/Operations must define numerator, denominator, failure domain, clock start/end, metadata/content/audit/key closure and actual staffing/dependency budget. |

## X1 assessment and distinguishing experiment

The retained X1 script and result hashes exactly match their recorded values:

- Script: `3c28ea257297de7038c403d349f1139121466c415aa80cb21460f0952c229320`.
- Result: `1cf415620c8d9ed610af51f48ed6b2481a16ef9a04ee70afe8033a7bc3071427`.

X1 tests a Python exception/transaction rollback, duplicate insertion, CAS and
two locally modeled external effects. Its warning at technology-options.md:808
is accurate. It does **not** test process death, power loss, the actual runner,
PostgreSQL, a real provider or throughput. Its SQL statements do not prove
that an application always uses the necessary transaction. The phrase
`crash-boundary experiment` in DEC-0006 should be read in this explicitly
modeled sense, not used alone as durability evidence.

The smallest additional experiment used here has three parts:

1. Actually kill an owned child before commit and after commit acknowledgement,
   then reopen the database from a different connection.
2. Restore synthetic state and distinguish an incremented old counter from a
   surviving current generation or a freshly established recovery generation.
3. Interleave object verification, collection and SQL finalization; compare an
   unguarded sequence with a shared transactional ownership transition.

Executed with Python 3.13.9, SQLite 3.51.2, Darwin arm64,
`journal_mode=delete`, `synchronous=2` (`FULL`), `fullfsync=1`. This ambient
SQLite also predates the documented WAL-reset fix. WAL was never enabled, no
dependency was changed, and this run does not qualify the ambient runtime.
The official source confirms the 3.51.3 fix and named backports.
[SQLite WAL documentation](https://www.sqlite.org/wal.html).

| Probe | Observed result | Claim supported |
|---|---|---|
| Five SIGKILL runs before commit | Every child return code `-9`; reopened job/outbox rows `[0,0]`; integrity `ok`. | Known pre-commit abrupt process death did not leave the half-transaction in this synthetic configuration. |
| Five SIGKILL runs after commit acknowledgement | Every child return code `-9`; reopened rows `[1,1]`; integrity `ok`. | These acknowledged synthetic commits survived process death while the OS remained running. |
| Restore then increment | Epoch became 8 and old epoch-8 token matched; consumed nonce and tombstone were missing; deleted bytes returned; metadata 8 exceeded restored floor 7. | Co-rollback state cannot establish the lost history. |
| Independent generation / explicit fresh-generation model | Both rejected old generation-A authority. | A comparison against non-restored authority distinguishes the old token; actual generation establishment and downstream enforcement remain unimplemented. |
| Unguarded object finalization | One accepted reference, no object bytes. | Verification before SQL finalization is not sufficient against collection. |
| Shared ownership state, finalizer wins / collector wins | Accepted 1 with bytes / accepted 0 without bytes. | The modeled CAS excludes the counterexample in both enumerated schedules. |

This does not cut power, crash the kernel/storage device, interrupt the commit
internals, exercise faulty `fsync`, run concurrent PostgreSQL or contact S3.
SQLite's atomicity model itself depends on storage/flush behavior, so even
five successful process-kill repetitions cannot establish power-loss safety.
[SQLite atomic commit assumptions](https://www.sqlite.org/atomiccommit.html).
The generation and GC sections are deterministic counterexample models,
not cryptographic or concurrent-product proofs. No throughput, distribution,
reliability probability, tenant isolation or deployment support is inferred.

Reproduce from the disposable evidence directory:

```sh
cd /Users/jamesryancooper/Projects/plectarium/projects/plectarium/local/architecture-verification/technology
python3 -I -B technology_probe.py > technology_probe_result.json
shasum -a 256 technology_probe.py technology_probe_result.json
```

Executed script SHA-256:
`22aac06348b612a0b5fc8d1b536080cbf4e3c5e6ca94c2b9429963f2ab0ee386`.
Retained result SHA-256:
`9ba958aa100022d91b5782669b9671cebd601d2da93c6957ff3b7e6288822639`.
The result contains interpreter/build identity, so its hash can differ on
another host even when every assertion passes. Only script/result files
remain in that directory; synthetic databases/files were removed by
`TemporaryDirectory`. The exact code and JSON are retained below so the
review does not depend on an untracked local directory being copied.

## Primary-source verification ledger

All reads were on 2026-09-26. `current` and `latest` pages are observations,
not dependency pins or immutable snapshots. No verbatim excerpts are needed.

| Source | Narrow verified fact / review use |
|---|---|
| [SQLite WAL](https://www.sqlite.org/wal.html) | Host-local coordination, one writer, separate durability settings and the documented WAL-reset fix. Supports retaining the patched-build gate, not a runtime qualification. |
| [SQLite atomic commit](https://www.sqlite.org/atomiccommit.html) | Filesystem/flush assumptions and failure boundaries; distinguishes process-kill evidence from power-loss evidence. |
| [PostgreSQL replication](https://www.postgresql.org/docs/current/warm-standby.html) | Asynchronous/default replication can lose commits at failover; synchronous configuration changes durability and latency tradeoffs. |
| [PostgreSQL SELECT](https://www.postgresql.org/docs/current/sql-select.html) | `SKIP LOCKED` is useful for queue claims and yields an inconsistent general view. |
| [AWS conditional writes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html) | Conditional put/multipart/delete behavior; no claim of a cross-store transaction. |
| [AWS presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) | Lifetime depends on URL and underlying credential validity, not an arbitrary suite membership record. |
| [TUF specification](https://theupdateframework.github.io/specification/latest/) | Retrieved version 1.0.36, last modified 2026-08-05; trusted metadata persistence/version/expiry checks. Existing source ledger version agrees. |
| [gVisor security](https://gvisor.dev/docs/architecture_guide/security/) | Sandbox plus separate host resource/network controls and residual trust. |
| [Python venv](https://docs.python.org/3/library/venv.html) | Base-interpreter and relocation constraints; a packaging test must cover more than copying a venv. |
| [Go cgo](https://pkg.go.dev/cmd/cgo) | Native-library and C cross-compiler concerns where cgo is selected. |

The workflow source ledger explicitly distinguishes fixture/code inspection
from runtime qualification and registry 404s from name ownership. This review
found no basis to reuse that ledger as technology-performance or staffing
evidence, and does not reassert its historical registry observations as current.

## Separate conclusions

**Design:** the provisional modular Python/SQLite/PostgreSQL/content-port
direction remains credible, with genuine alternatives and retained gates.
VT-01 and VT-02 require explicit recovery/publication invariants and owner
acceptance before the affected contracts are considered implementation-ready.
Do not treat a list of correct primitives as a proof of their composition.

**Implementation:** the repository's internal contract library is not the
proposed control plane, runner, object adapter or trust service. This review
implemented no product behavior. Its counterexamples expose decisions a
future implementation must make; its corrected models are not that implementation.

**Qualification:** X1 plus this probe do not qualify durability, containment,
cross-mode parity, a provider, a supported BOM, SLO/RPO/RTO or a mature release.
The all-mode operating/packaging matrix and actual workload, recovery and
adversarial evidence remain required. The coordinating lead owns declared
repository validator execution and integrity routing; this workstream ran
only its bounded probe and report-consistency checks.

## Exact reproducible code and result

```python
"""Bounded architecture counterexamples; no product or power-loss qualification.

Only synthetic files under this script's directory are created. Temporary files
are removed when the run ends. The parent kills only child processes it starts.
Run with Python 3.11+ on a POSIX host. No imports outside the standard library.
"""
import hashlib
import json
import os
import platform
import select
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def connect(path):
    db = sqlite3.connect(path, isolation_level=None)
    assert db.execute("PRAGMA journal_mode=DELETE").fetchone()[0] == "delete"
    db.execute("PRAGMA synchronous=FULL")
    if platform.system() == "Darwin":
        db.execute("PRAGMA fullfsync=ON")
    return db


def child(path, phase):
    db = connect(path)
    db.executescript("CREATE TABLE jobs(id PRIMARY KEY); "
                     "CREATE TABLE outbox(id PRIMARY KEY);")
    db.execute("BEGIN IMMEDIATE")
    db.execute("INSERT INTO jobs VALUES(1)")
    db.execute("INSERT INTO outbox VALUES(1)")
    if phase == "after_commit":
        db.execute("COMMIT")
    print(phase, flush=True)
    time.sleep(60)  # The parent kills this owned child immediately after READY.
    raise AssertionError("parent did not kill the child")


def process_kill_probe(root):
    results = []
    for phase, expected in (("before_commit", [0, 0]),
                            ("after_commit", [1, 1])):
        observations = []
        for repetition in range(5):
            path = root / (phase + str(repetition) + ".db")
            process = subprocess.Popen(
                [sys.executable, "-I", "-B", str(Path(__file__).resolve()),
                 "--child", str(path), phase],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            try:
                ready, _, _ = select.select([process.stdout], [], [], 10)
                assert ready, "child did not signal its phase within 10 seconds"
                assert process.stdout.readline().strip() == phase
                process.kill()
                _, errors = process.communicate(timeout=10)
                assert process.returncode == -9 and not errors
            finally:
                if process.poll() is None:
                    process.kill()
                    process.communicate(timeout=10)
            db = connect(path)
            rows = [db.execute("SELECT count(*) FROM " + table).fetchone()[0]
                    for table in ("jobs", "outbox")]
            integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
            assert rows == expected and integrity == "ok"
            observations.append({"job_outbox_rows": rows,
                                 "integrity_check": integrity,
                                 "child_returncode": process.returncode})
            db.close()
        results.append({"phase": phase, "repetitions": observations})
    return results


def restore_probe(root):
    live, backup = root / "live.db", root / "backup.db"
    object_path, object_backup = root / "evidence.bin", root / "evidence.backup"
    object_path.write_bytes(b"synthetic evidence, no personal data\n")
    shutil.copyfile(object_path, object_backup)
    db = connect(live)
    db.executescript("""
        CREATE TABLE state(epoch INTEGER, generation TEXT, metadata INTEGER);
        INSERT INTO state VALUES(7,'generation-A',7);
        CREATE TABLE consumed(nonce TEXT PRIMARY KEY);
        CREATE TABLE tombstones(object_id TEXT PRIMARY KEY);
    """)
    backup_db = connect(backup)
    db.backup(backup_db)
    backup_db.close()
    db.execute("BEGIN IMMEDIATE")
    db.execute("UPDATE state SET epoch=8,metadata=9")
    db.execute("INSERT INTO consumed VALUES('bundle-N')")
    db.execute("INSERT INTO tombstones VALUES('evidence')")
    db.execute("COMMIT")
    object_path.unlink()
    old_issued_epoch = 8
    before_restore = {
        "nonce_already_consumed": bool(db.execute(
            "SELECT 1 FROM consumed WHERE nonce='bundle-N'").fetchone()),
        "tombstone_present": bool(db.execute(
            "SELECT 1 FROM tombstones WHERE object_id='evidence'").fetchone()),
        "object_present": object_path.exists(),
        "trusted_metadata_version": db.execute(
            "SELECT metadata FROM state").fetchone()[0],
    }
    db.close()
    shutil.copyfile(backup, live)  # All database handles are closed.
    shutil.copyfile(object_backup, object_path)
    db = connect(live)
    db.execute("UPDATE state SET epoch=epoch+1")
    epoch, generation, metadata = db.execute("SELECT * FROM state").fetchone()
    after_restore = {
        "restored_then_incremented_epoch": epoch,
        "old_token_passes_integer_equality": old_issued_epoch == epoch,
        "old_nonce_appears_unconsumed": not bool(db.execute(
            "SELECT 1 FROM consumed WHERE nonce='bundle-N'").fetchone()),
        "tombstone_lost": not bool(db.execute(
            "SELECT 1 FROM tombstones WHERE object_id='evidence'").fetchone()),
        "deleted_object_restored": object_path.exists(),
        # Signature/expiry validation are assumed true, not implemented here.
        "unexpired_metadata_8_passes_restored_version_floor": 8 > metadata,
    }
    external_current_generation = "generation-B"  # Outside the restore set.
    reset_generation = "generation-C"  # Distinct-generation ceremony model.
    protections = {
        "external_current_generation_rejects_old_token":
            generation != external_current_generation,
        "explicit_generation_reset_rejects_old_bundle":
            generation != reset_generation,
        "reset_requires_fresh_approval": True,
        "external_tombstone_reconciliation_would_withhold_evidence":
            before_restore["tombstone_present"],
    }
    assert before_restore == {
        "nonce_already_consumed": True, "tombstone_present": True,
        "object_present": False, "trusted_metadata_version": 9}
    assert all(after_restore[key] for key in after_restore if key !=
               "restored_then_incremented_epoch")
    assert epoch == 8 and all(protections.values())
    db.close()
    return {"before_restore": before_restore,
            "after_naive_restore": after_restore,
            "modeled_independent_protections": protections}


def publication_probe(root):
    payload = b"synthetic artifact\n"
    digest = hashlib.sha256(payload).hexdigest()
    path = root / "unsafe-object"
    path.write_bytes(payload)
    db = connect(root / "unsafe-publication.db")
    db.execute("CREATE TABLE accepted(digest TEXT PRIMARY KEY)")
    verified = hashlib.sha256(path.read_bytes()).hexdigest() == digest
    assert db.execute("SELECT count(*) FROM accepted").fetchone()[0] == 0
    path.unlink()  # GC sees no reference before finalization commits.
    db.execute("INSERT INTO accepted VALUES(?)", (digest,))
    unsafe = {"verified_before_gc": verified,
              "accepted_reference_count": db.execute(
                  "SELECT count(*) FROM accepted").fetchone()[0],
              "bytes_present_after_finalize": path.exists()}
    assert unsafe == {"verified_before_gc": True,
                      "accepted_reference_count": 1,
                      "bytes_present_after_finalize": False}
    db.close()

    protected = []
    for order in ("finalizer_first", "gc_first"):
        path = root / order
        path.write_bytes(payload)
        db = connect(root / (order + ".db"))
        db.executescript("""
            CREATE TABLE object_state(id INTEGER PRIMARY KEY, state TEXT);
            INSERT INTO object_state VALUES(1,'ready');
            CREATE TABLE accepted(id INTEGER PRIMARY KEY);
        """)

        def finalize():
            db.execute("BEGIN IMMEDIATE")
            won = db.execute("UPDATE object_state SET state='referenced' "
                             "WHERE id=1 AND state='ready'").rowcount
            if won:
                db.execute("INSERT INTO accepted VALUES(1)")
            db.execute("COMMIT")
            return won

        def gc():
            db.execute("BEGIN IMMEDIATE")
            won = db.execute("UPDATE object_state SET state='deleting' "
                             "WHERE id=1 AND state='ready'").rowcount
            db.execute("COMMIT")
            if won:
                path.unlink()
            return won

        if order == "finalizer_first":
            finalized, collected = finalize(), gc()
        else:
            collected, finalized = gc(), finalize()
        accepted = db.execute("SELECT count(*) FROM accepted").fetchone()[0]
        assert (accepted == 0 or path.exists()) and finalized + collected == 1
        protected.append({"order": order, "finalized": finalized,
                          "gc_claimed": collected, "accepted": accepted,
                          "bytes_present": path.exists()})
        db.close()
    return {"unguarded_schedule": unsafe,
            "shared_transactional_state_schedules": protected}


def run():
    with tempfile.TemporaryDirectory(prefix="synthetic-probe-", dir=ROOT) as temp:
        root = Path(temp)
        db = connect(root / "environment.db")
        environment = {
            "python": platform.python_version(), "executable": sys.executable,
            "sqlite": sqlite3.sqlite_version,
            "sqlite_source_id": db.execute("SELECT sqlite_source_id()").fetchone()[0],
            "os": platform.system(), "architecture": platform.machine(),
            "journal_mode": db.execute("PRAGMA journal_mode").fetchone()[0],
            "synchronous": db.execute("PRAGMA synchronous").fetchone()[0],
            "fullfsync": db.execute("PRAGMA fullfsync").fetchone()[0],
        }
        db.close()
        return {
            "environment": environment,
            "process_kill": process_kill_probe(root),
            "restore": restore_probe(root),
            "publication_gc": publication_probe(root),
            "limitations": [
                "Synthetic model, no Plectarium implementation tested",
                "SIGKILL at known phase boundaries only, not during commit",
                "No power loss, filesystem/device crash, WAL or faulted fsync",
                "No cryptography, TUF verifier, real broker or external authority",
                "Distinct recovery generation strings model a required protocol",
                "No PostgreSQL, S3, replication, network, tenant or load test",
                "No dependency, service, production data or external mutation",
            ],
        }


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--child":
        child(Path(sys.argv[2]), sys.argv[3])
    else:
        assert len(sys.argv) == 1
        print(json.dumps(run(), indent=2, sort_keys=True))
```

```json
{
  "environment": {
    "architecture": "arm64",
    "executable": "/Users/jamesryancooper/.homebrew/opt/python@3.13/bin/python3.13",
    "fullfsync": 1,
    "journal_mode": "delete",
    "os": "Darwin",
    "python": "3.13.9",
    "sqlite": "3.51.2",
    "sqlite_source_id": "2026-01-09 17:27:48 b270f8339eb13b504d0b2ba154ebca966b7dde08e40c3ed7d559749818cb2075",
    "synchronous": 2
  },
  "limitations": [
    "Synthetic model, no Plectarium implementation tested",
    "SIGKILL at known phase boundaries only, not during commit",
    "No power loss, filesystem/device crash, WAL or faulted fsync",
    "No cryptography, TUF verifier, real broker or external authority",
    "Distinct recovery generation strings model a required protocol",
    "No PostgreSQL, S3, replication, network, tenant or load test",
    "No dependency, service, production data or external mutation"
  ],
  "process_kill": [
    {
      "phase": "before_commit",
      "repetitions": [
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            0,
            0
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            0,
            0
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            0,
            0
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            0,
            0
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            0,
            0
          ]
        }
      ]
    },
    {
      "phase": "after_commit",
      "repetitions": [
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            1,
            1
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            1,
            1
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            1,
            1
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            1,
            1
          ]
        },
        {
          "child_returncode": -9,
          "integrity_check": "ok",
          "job_outbox_rows": [
            1,
            1
          ]
        }
      ]
    }
  ],
  "publication_gc": {
    "shared_transactional_state_schedules": [
      {
        "accepted": 1,
        "bytes_present": true,
        "finalized": 1,
        "gc_claimed": 0,
        "order": "finalizer_first"
      },
      {
        "accepted": 0,
        "bytes_present": false,
        "finalized": 0,
        "gc_claimed": 1,
        "order": "gc_first"
      }
    ],
    "unguarded_schedule": {
      "accepted_reference_count": 1,
      "bytes_present_after_finalize": false,
      "verified_before_gc": true
    }
  },
  "restore": {
    "after_naive_restore": {
      "deleted_object_restored": true,
      "old_nonce_appears_unconsumed": true,
      "old_token_passes_integer_equality": true,
      "restored_then_incremented_epoch": 8,
      "tombstone_lost": true,
      "unexpired_metadata_8_passes_restored_version_floor": true
    },
    "before_restore": {
      "nonce_already_consumed": true,
      "object_present": false,
      "tombstone_present": true,
      "trusted_metadata_version": 9
    },
    "modeled_independent_protections": {
      "explicit_generation_reset_rejects_old_bundle": true,
      "external_current_generation_rejects_old_token": true,
      "external_tombstone_reconciliation_would_withhold_evidence": true,
      "reset_requires_fresh_approval": true
    }
  }
}
```

## Reviewed source identities

These hashes identify the reviewed bytes before any follow-up correction.
They are provenance, not a new integrity manifest or a claim of clean Git state.
Paths in this block are suite-repository relative.

```text
d71eb251e4d326c76a97f83e0535f13985477aabe37a86f9c5779c0adc6bbe14  .agent/decisions/DEC-0005-source-change-workflow-and-semantic-parity.md
2da4a4f37bb6d48f2eb190e744bf379967dcbe583dbd9fab40423b9d9a8d1742  .agent/decisions/DEC-0006-mode-boundaries-and-uncertain-effects.md
92d603170fb289503d7c1a6b43d6b475359b575961e6b06a86a71447deee0bce  .agent/decisions/DEC-0007-technology-profiles-and-operating-targets.md
34d5a11fe47728852f464abed2d348e6a771d6f7c904ef6db39479983824bed4  docs/architecture/2026-09-26/technology-options.md
f15a863a54027cb47148a74f1c8a1397d8a2f9a2e3bb14777b750e093c322d51  docs/architecture/2026-09-26/target-architecture.md
45553a77228997262e9a9705914357428af5af9d44c4fb042f72c973a371666d  docs/architecture/2026-09-26/workflow-options.md
d4e1c93fa117766a7d87343a4419113e0ede784902dc1d275f470fbf517727eb  docs/architecture/2026-09-26/question-register.md
c2d4e902e34177fbb7e35b4302c94431101ac7b67a228eea9ed4274901ef39de  docs/architecture/2026-09-26/question-register.json
f9e90ae1f3eb924e9ecfc021fa6a17552efa0c7ab56ffaf6ee96f014334f44b7  docs/architecture/2026-09-26/technology-sources.json
bdfd432de3b7f2ed7e83d5dea9fc756189fc666feea78262f6a940dde875ce3e  docs/architecture/2026-09-26/workflow-sources.json
bfb022ad4f050025e9deb732f4bb6b224de570de064e3734cc1cea879bc457bd  docs/architecture/2026-09-26/backlog.md
8a4378f6724aed923602bb2469b3198999a14dc0c186d56d171b8585d8646575  plectarium-product-build-packet-v1/spec/failure-recovery-and-idempotency.md
62d39848facaa4209b586ffaed62a988d23e29f6a3cf717bfb3ab4cc01a49f75  plectarium-product-build-packet-v1/spec/operations-slos-and-migrations.md
d36ec4d5761912d78b60fdea2ac8205afed7c246c8e91c047541b83ef179da66  plectarium-product-build-packet-v1/spec/deployment-modes.md
e1cb54c2de257b1df79b7d252f2935b23b54c61bec97c54decc31138f84f6211  plectarium-product-build-packet-v1/spec/runner-coordination.md
7bd12bc1dfd98782b4f503cb2bead676ec966a486e3f9add82dfb554e0dc9c53  plectarium-product-build-packet-v1/spec/api-event-and-queue-contracts.md
94f4e4913268ce7e3b31f29d59bfe84e857b5bc81f472c0aea60f4e952edf280  plectarium-product-build-packet-v1/spec/artifact-result-provenance.md
92989ce67a5e327a7d1672164cedc89ffe1d46c48287dc46cf64035994efe5cf  plectarium-product-build-packet-v1/spec/privacy-retention-and-audit.md
c608bb23124c3761f9a9e5cb1492f9213906ca5f6bdcd6b9184d3600a21abdb1  plectarium-product-build-packet-v1/spec/scheduling-quotas-and-retention.md
1f27fb144ddd2241512e5eebff94063060267ae3718629baca4354b5c023160d  plectarium-product-build-packet-v1/spec/identity-tenancy-and-access.md
27ee4bb5c8f42f2876e458cd07b74aa7994b4d0bf970bddd1bacc0dc98eca66d  plectarium-product-build-packet-v1/spec/job-lifecycle.md
```
