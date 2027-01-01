---
type: guide
title: Long request continuity
tags: [intake, continuity, job_board, attribution, receipts, Qwen4]
status: documentation
---
# Long request continuity and recurring reconciliation

A long message can contain several jobs and decisions. If the Dot works on only the last sentence, important requests may get lost. This workflow turns what you said into a checklist that the Dot can review again whenever it returns to the project.

Written and checked 2026-12-31 UTC. Documentation pattern only.

## Table of contents

* [Intake and continuity](#intake-and-continuity)
* [Reconcile during active work](#reconcile-during-active-work)
* [Agent first index](#agent-first-index)
* [Qwen 4 35B implementation guidance](#qwen-4-35b-implementation-guidance)
* [Contributors and verification](#contributors-and-verification)

## Intake and continuity

For example, use a request longer than 50 words as a signal to extract a small working specification rather than relying on conversation length or memory. Short requests can also contain several jobs. Count words only as a planning hint, never as a permission rule. Read the relevant authorized context; do not import every past conversation or treat old requests as current approval.

1. Record the requested outcome, boundaries, success criteria, dependencies, available budget and preserved behavior. Resolve material uncertainty from existing evidence before asking. Use the [memory first intake checklist](MEMORY_FIRST_INTAKE.md) for the first question and each required field. Break the outcome into independently verifiable results rather than splitting every sentence into a task.
2. Search the existing job catalog for the same intended effect, target and scope. If it already exists, update its record and link the new request as evidence. A changed requirement is a revision of the objective or a distinct job with a documented relationship. Do not merge unrelated work merely because titles match. Keep superseded instructions for provenance, but follow the current authorized scope.
3. Assign one stable job ID to each effect, one accountable worker, one source or record identity and one intended destination. Assign a separate attempt ID each time a verified retry is authorized. Preserve blockers, dependency edges and next actions. Use source pins and isolated writers where applicable.
4. Prefer direct supported actions. Delegate independent research, source changes or review where necessary; reserve target device work for cases that need native state and actual acceptance. Do not make agent availability, model labels or a proposed plan substitute for authorization.
5. Track accepted, started, source tested, reviewed, published, installed and verified separately, with the actual timestamp and evidence for each reached stage. Unknown values remain unknown. Attribute research, drafting, execution, test and review to the actual agent/model and execution surface; record unknown revision explicitly. A test or publication receipt never establishes native success.

## Reconcile during active work

A short checkpoint, for example after 15 minutes, can reconcile incoming requests and original worker receipts. A second review at 25 minutes can compare progress since the previous review and advance a ready independent dependency. These intervals are illustrative; use the cadence actually supported by the product and allowed budget. A recurring job board is a summary, not a new job dispatcher. Avoid repeated empty notifications, duplicate schedules and unsupported polling. See [scheduling](SCHEDULING.md) and [reliable receipts](RELIABILITY.md).

At each checkpoint:

* Read the original attempt and destination receipt first. Acknowledge a terminal receipt once, recording its evidence and next step. If delivery or an external effect is uncertain, hold that effect and reconcile before any retry.
* Compare the prior and current verified stages. For each open job record one concrete next deliverable, owner and prerequisite. Return blocked work to its accountable owner only when evidence supports a corrective step. Continue authorized independent work.
* Add new requests only after checking whether they are new, refinements, duplicate requests or superseded work. Report meaningful new outcomes, actionable blockers or the requested digest, not a list of repeated checks.
* Close only after intended acceptance or documented cancellation; stop checking the exact finished job. Never report a staged build, accepted handoff or running state as completed delivery.

## Agent first index

Use a human readable board and a machine readable catalog with stable IDs, searchable category and tags, status, accountable owner/worker, dependency IDs, source pin or record identity, intended target alias, stage timestamps, receipt references, next action, blocker, model and execution surface. Keep private data and recovery artifacts in protected local storage; public examples use fictional aliases only. Link indexes to the [knowledge wiki](LLM_WIKI.md), [map](MIND_MAP.md) and [job board](JOB_BOARD.md). A compact sample follows; it is not a real task or execution receipt.

```json
{
  "job_id": "DEMO_DOC_01",
  "category": "Documentation",
  "tags": ["accessibility", "continuity"],
  "status": "source_reviewed",
  "owner": "example_owner",
  "worker": "example_worker",
  "attempt_id": "DEMO_ATTEMPT_01",
  "dependencies": [],
  "source_ref": "fictional_revision",
  "target": "example_app",
  "accepted_at": "2030-01-01T12:00:00Z",
  "started_at": "2030-01-01T12:01:00Z",
  "source_tested_at": "2030-01-01T12:04:00Z",
  "reviewed_at": "2030-01-01T12:06:00Z",
  "published_at": null,
  "installed_at": null,
  "verified_at": null,
  "receipt_ref": "DEMO_RECEIPT_01",
  "model": "unknown",
  "execution_surface": "fictional_source_fixture",
  "next_action": "verify candidate in target environment",
  "blocker": null
}
```

## Qwen 4 35B implementation guidance

Validate fields before using them. Resolve stable job and attempt identity, require exact original receipts, and hold contradictory states. Report only allowed evidence and current stage. Detect dependency loops and conflicting write scopes before dispatch. If a task is ready, advance one bounded authorized next step. If blocked, record the specific prerequisite. Never reuse a previous permission for a materially different operation. Do not publish private prompts, local paths, tokens, personal records or real account and device identities. Do not invent model, version, schedule, usage or delivery facts. This guide does not install a job board, configure a scheduler or guarantee continuous operation.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Writing credit: Astra, OpenAI assistant; exact served model revision unavailable. See [the section attribution record](SECTION_ATTRIBUTION.json).
