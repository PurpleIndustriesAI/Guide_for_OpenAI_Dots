---
type: guide
title: Developer playbook
tags: [software, github, codex, review, tests, receipts, Qwen4]
status: documentation
---
# Developer playbook

Use a small, well defined change as the unit of delivery. A source change, a build and a native deployment are different deliverables. Parallel work is useful when the tasks do not compete for the same code, files, credentials, devices or budget.

## One change, one accountable owner

> Fix the fictional dashboard's incorrect empty state. Preserve existing permissions and the public API. Start from the approved revision. Add a regression test, independently review the exact candidate and return the resulting revision, tests and rollback. Do not merge or deploy until authorized.

The Dot can coordinate. Use an eligible research or source worker for independent investigation, a direct tool for deterministic checks, and a separate Work or Codex task when its demonstrated capability is needed. A model name is not a guarantee of access, speed or billing. Label the actual model when reported; otherwise mark it unknown.

Use one distinct deliverable per session. Continue corrections in that session while it retains the right scope and context. Start a separate session for an unrelated deliverable. One writer per overlapping file and one operator per overlapping native action. Avoid sending the whole chat to a worker when a compact specification will do.

## Compact job record

| Field | Fictional example |
| --- | --- |
| ID and attempt | UI001, attempt 1 |
| Scope | Dashboard empty state only |
| Base | Approved source revision |
| Owner | One named source worker |
| Acceptance | Original regression and relevant existing tests; matching native result |
| Evidence | Candidate digest, test receipt, independent review, actual environment |
| Next step | Review or authorized release, depending on result |

A job is completed only at its agreed acceptance stage. Store separate times for acceptance of work, implementation, testing, publication, installation and verification. Keep earlier failed attempts and exact reasons.

## Requested behavior and material limitations

Review any restriction added beyond the agreed outcome. Correct avoidable unrequested behavior in tested code, retain necessary safeguards, and disclose remaining material limitations in an accessible, searchable register. See [limitations and antifeatures](LIMITATIONS.md).

## Safe release

Pin and inspect the base. Implement the smallest compatible correction. Review actual errors as well as success. Use the normal authorized repository and release route, verify the exact remote revision and build artifact, and confirm rollback. Deployment and target acceptance need their own receipts; a staged package is not an installed application.

If a write might have happened but its receipt is missing, inspect the destination before retrying. If the result remains uncertain, hold that effect and continue other ready work. Do not add new permissions just to make a test pass.

## Qwen 4 35B and other routine workers

If an external or local worker is available, qualify it on synthetic work before giving it real data or a write capability. Start with exact formatting, a small known coding answer, bytes and hash verification, an expected failure and return of a precise receipt. A verified deterministic tool is preferable to asking a language model to copy exact bytes. Use a trusted narrow adapter, no raw credentials, no invented tool names and no uncontrolled external authority. Report the actual worker, model revision if known, tool surface, expected and observed result, cost and elapsed time.

Do not assume a specific model is installed, accessible through a Dot or covered by a subscription. For a private local model, the model, license, host and supported tool route need separate verification.

See [delivery workflow](WORKFLOW.md), [request continuity](REQUEST_CONTINUITY.md), [job board](JOB_BOARD.md), [reliability](RELIABILITY.md) and [measurement](MEASUREMENT.md).
