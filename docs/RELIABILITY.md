---
type: guide
title: Reliable handoffs and acceptance
id: GUIDE03
category: Reliability
tags: [acceptance, rollback, receipts]
status: documentation
---
# Reliable handoffs and acceptance

An AI may say it handed a job to a worker, but that is not the same as the job being done. If you ask it to repair a button, you want to see the button work in the actual app. The examples below show how to verify the result and recover if work stops or disappears.

A dispatch receipt, scheduled check or worker message is not proof of completion. Verify the intended effect independently.

| Failure mode | Recovery |
| --- | --- |
| Acknowledged but not run | Keep the job open and check durable task status. |
| Timeout after a possible write | Read the authoritative destination; do not retry blindly. |
| Competing writers | Hold overlapping changes; reconcile ownership and revision before resuming. |
| Candidate tested but live result stale | Verify the approved release identity and fresh observable behavior. |
| Missing permission | Hold the action and ask for the exact prerequisite. |
| Repeated unchanged status | Track check time separately from meaningful progress; escalate once with evidence and a next decision. |
| Regression detected | Preserve evidence and restore the approved prior version using the agreed rollback, then retest. |

## Table of contents

* [Acceptance ladder](#acceptance-ladder)
* [Verification checklist](#verification-checklist)
* [Synthetic regression cases](#synthetic-regression-cases)
* [Publication, installation and verification](#publication-installation-and-verification)
* [Contributors and verification](#contributors-and-verification)

## Acceptance ladder

Ready → Dispatched → Acknowledged → Running → Candidate → Reviewed → Published → Installed where applicable → Verified. For local or unpublished deliverables, record which stages do not apply rather than inventing them. A job may also be Held, Failed or Unknown. Track notification delivery independently of job state. Claim only stages supported by fresh evidence.

## Verification checklist

* Confirm work ID, scope, target permission and base revision.
* Retain baseline test, exact diff and candidate digest.
* Confirm independent review and passing original plus regression tests.
* Confirm the approved publication and actual target behavior.
* Preserve rollback and verify it in a safe fixture.
* Reconcile duplicate attempts and unknown effects.
* Record evidence, elapsed time and actual usage surface, or state unknown.
* Reconcile unrequested restrictions and retained material boundaries against the [limitations register pattern](LIMITATIONS.md); verify actual restored behavior or protected alternative.

## Synthetic regression cases

1. An acknowledgment alone produces zero verified outcomes.
2. A lost reply after an applied change leads to readback and one effect, not duplicate execution.
3. Conflicting writers cannot both update the same scope.
4. A correct source revision with stale observed behavior fails acceptance.
5. An unsuccessful candidate can be reverted while preserving previously passing behavior.
6. An explicit denied permission remains held, even when another route exists.
7. A completed job has no unnecessary follow up dispatch; unrelated ready work may advance.

The guide is documentation. These cases are acceptance requirements, not claims of live tests performed by this repository.

A scheduled run, unchanged poll or completed task indicator is only a status observation. Use the [scheduling receipt and stop rules](SCHEDULING.md) to distinguish it from verified progress.

## Publication, installation and verification

A published artifact exists at an exact destination revision. An installed artifact is present on the intended system. A verified outcome requires a fresh acceptance check through that system’s actual entry point, matching the agreed source and expected result. Track these separately. If installation is blocked, preserve the reviewed artifact and record the real prerequisite; do not report a deployment or silently expand permission.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
