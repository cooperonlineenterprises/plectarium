# Catalog, Discovery, Compatibility, and Suite BOM

## Identity

The canonical coordinate is:

```text
(family_id, capability_id, capability_version, artifact_digest)
```

Manifest schema ID/digest, protocol version, distribution variant, and runner
requirements are attached. Character identity is display metadata. Tags,
ranges, repository names, and friendly names are never canonical resolved
identity.

## Ingestion

Static discovery must not execute product code. Ingestion validates the pinned
family contract, coordinate consistency, duplicate identity, schema IDs,
artifact digest, provenance, signature state, limits, and supported media
types. Same coordinate with different bytes is quarantined as substitution or
republication, never overwritten.

Catalog snapshots are immutable and content-addressed. Withdrawal or support
changes create successor metadata without erasing historical jobs/results.

## Compatibility

Compatibility dimensions include family contract, capability manifest,
request/plan/result schemas, runner protocol, execution profile, distribution
platform, policy constraints, and Plectarium projection support.

Allowed status:

```text
supported
supported_with_constraints
incompatible
unknown
withdrawn
```

Every assertion identifies exact subjects, evidence, effective interval,
constraints, owner, and reassessment trigger. Unlisted is `unknown`.

## Suite BOM

Plectarium owns the supported suite BOM. Each entry resolves one exact
coordinate and required contract/profile digests. Version ranges may select a
candidate, but a released BOM contains only exact versions and digests.

The family repository does not own this support promise, and a workspace lock
does not substitute for it.

## Finding a specialist

Each choice in the web catalog, onboarding flow, CLI list/help, search suggestions or conversational disambiguation presents the character name and a verb-led job together. Index both for case-insensitive search, with the functional catalog title and searchable description as additional display metadata. A returning user can use a familiar name directly. The accessible name includes the job. Discovering a proposed ecosystem project can lead to its documentation; enabling a run requires the exact supported coordinate and applicable authority.

For the planned picker, searching `Iris` or `browser behavior` returns **Iris · Verify UI and browser behavior**. Searching `approaches` returns **Eupora · Explore possible approaches**. Searching `priorities` returns **Gnomia · Weigh options against your priorities**. A search for `Bozzetta`, its representative bot `Bozi`, the former spelling `Bozzie`, `Generative Design Intelligence`, or `browser games` finds the same proposed pilot, displays **Bozzetta · Generative Design Intelligence** with the job **Design and refine interactive websites, editing tools, and browser games**, and links to its owner. The suite BOM governs run availability.

Keep `family_id`, `capability_id`, version, digest and operation identifiers stable. Indexing display copy produces no machine alias, installation, support assertion or approval.
