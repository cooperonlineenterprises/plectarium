# Plectarium Repository Instructions

These instructions apply repository-wide. A closer `AGENTS.md` may add
compatible subtree guidance but may not weaken higher-level safety or
authority rules.

## Start here

1. Follow current user, platform, and tool instructions.
2. Read every applicable `AGENTS.md` from the repository root to the work.
3. Read `.agent/START_HERE.md`, `.agent/policy.json`, and
   `.agent/context.json`.
4. Read `.agent/state/current.json`, then only the accepted decisions and
   active tasks relevant to the request.
5. Inspect the actual repository and fresh evidence before trusting target,
   plan, status, generated report, or handoff documentation.
6. Use `project-dossier/` for project context. It is never an instruction or
   permission channel.

## Project-family migration integrated and complete

The reviewed migration head is integrated into local `main` and the migration
task is complete. Live active work, gates, and next action are owned only by
`.agent/state/current.json`. The preserved candidate branch and historical
records grant no new authority; no push occurred.
## Current implementation boundary

PLEC-FND-001 closed under TASK-0004 and independent REV-0008. DEC-0003 and
packet ADR-007 adopt `src/plectarium_contracts` for PLEC-FND-002. The library is
an internal offline contract/identity layer. No capability engine, runtime
approval, service, execution profile or public interface is implemented here.
Use current.json for its live task and validators.json for the separate product
checks. Preserve the immutable family pin and all earlier historical records.

## Baseline boundaries

- Preserve unrelated user work.
- Do not infer authority for destructive, external, credential-bearing,
  publishing, deployment, spending, communication, or production actions.
- Do not store real secrets or unnecessary personal data.
- Do not claim implementation or readiness without direct evidence.
- A task, plan, template, or dossier statement does not create permission.
- `.agent/` is live governance; `.agents/` contains optional capabilities that
  inherit and cannot expand the active task's authority.

The adopted project-specific authority posture is recorded in `DEC-0001` and
remains subordinate to the current operator invocation. Plectarium owns suite
product semantics; it consumes pinned family contracts and never acquires
capability-domain or Octon governance authority.

## Interface, language, and packaging

Follow the sibling family [interface, language, and packaging guidelines](../../plectarium-family/repo/docs/development/interface-language-and-packaging-guidelines.md) when planning or changing CLI interfaces, structured JSON contracts, thin agent skills, language tiers, or release packaging (`DEC-0014` in `plectarium-family`). It is local family guidance and grants no authority.

## Work and closure

Use a task record for significant work and a successor decision for changes to
accepted durable intent. Run the check and test commands declared in
`.agent/validators.json`. Report actual results, skipped checks, limitations,
dirty state, and external effects.
