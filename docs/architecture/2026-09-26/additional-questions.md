# Additional questions from the operator

Source: current architecture decision-pass request, 2026-09-26. Identifiers and
question wording are preserved for navigation; answers live in the single
question register and owning decision records.

<a id="A01"></a>
## A01

What first complete user workflow should Plectarium make substantially easier?
Identify the user, task, participating capabilities, useful outcome, and initial milestone.

<a id="A02"></a>
## A02

How will standalone and suite operation preserve equivalent domain behavior for
equivalent inputs and permissions? Cover results, completion, provenance,
installation, and troubleshooting. Identify legitimate differences in presentation,
coordination metadata, and operational overhead.

<a id="A03"></a>
## A03

Who selects and coordinates workflow steps, interprets conflicting results,
requests further evidence, and authorizes downstream action? Distinguish
Plectarium, capabilities, humans, and external harnesses.

<a id="A04"></a>
## A04

How are results bound to compatible subjects, revisions, configurations,
environments, and scopes? How are stale, partial, conflicting, or missing results handled?

<a id="A05"></a>
## A05

How can capabilities and family contracts evolve independently? Address supported
combinations, semantic compatibility, migration, deprecation, and rollback.

<a id="A06"></a>
## A06

What evidence is required before stabilizing shared contracts or extracting a
shared runtime or SDK? Distinguish genuinely common requirements from conventions
inherited from an early implementation.

<a id="A07"></a>
## A07

Where are permissions, tenant boundaries, credentials, and execution isolation
enforced? Trace enforcement through the control plane, runner, capability, and
underlying tools, including faulty or untrusted components.

<a id="A08"></a>
## A08

How are uncertain outcomes, retries, duplicate effects, cancellation, and recovery
handled when execution and reporting fail separately? Include an external effect
occurring before success is reported.

<a id="A09"></a>
## A09

Which deployment modes should the first release support? Define installation,
authentication, credentials, storage, updates, export, and recovery, including
operation without an account or network connection.

<a id="A10"></a>
## A10

What workload, performance, portability, operational, and cost requirements should
determine technology choices? Distinguish measurements, estimates, and proposed targets.
