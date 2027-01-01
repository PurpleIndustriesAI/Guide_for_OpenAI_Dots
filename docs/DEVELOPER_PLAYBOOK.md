---
type: guide
title: Developer playbook
status: documentation
id: GUIDE17
category: Development
tags: [github, codex, review, Qwen4]
---
# Developer playbook

Imagine asking a Dot to repair a broken feature in an app. You want it to figure out what broke, assign the fix to the right worker, and show you that the installed app now works. This page breaks that journey into small steps so a failed build or another worker does not erase your progress.

Work on one small, clear change at a time. Editing code, turning the code into a program and installing it on your computer are separate steps. Parallel work is useful when the tasks do not compete for the same code, files, credentials, devices or budget.

## Table of contents

* [One change, one accountable owner](#one-change-one-accountable-owner)
* [Compact job record](#compact-job-record)
* [Requested behavior and material limitations](#requested-behavior-and-material-limitations)
* [Repository access and first change](#repository-access-and-first-change)
* [Safe release](#safe-release)
* [Qwen 4 35B and other routine workers](#qwen-4-35b-and-other-routine-workers)
* [Contributors and verification](#contributors-and-verification)

## One change, one accountable owner

> Fix the fictional dashboard's incorrect empty state. Preserve existing permissions and the public API. Start from the approved revision. Add a regression test, independently review the exact candidate and return the resulting revision, tests and rollback. Do not merge or deploy until authorized.

The Dot can coordinate. For example, assign Astra to independent source research or review when available, Codex to implementation or target deployment where its tools are needed, and a qualified routine worker to a proven repeatable check. Prefer direct supported work and deterministic checks when they satisfy the same acceptance standard. A model name is not a guarantee of access, speed or billing. Label the actual model when reported; otherwise mark it unknown.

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

## Repository access and first change

Connect the intended repository through the [GitHub setup steps](COMPUTERS_AND_PERMISSIONS.md). The standard GitHub app reads repositories. Verify the available and authorized write capability separately. Identify repository owner, visibility, exact source revision, current branch and permitted destination. Use an isolated worktree or source environment where supported. Do not overwrite unrelated local work. For Codex cloud work, prepare an appropriate environment and access first; for deployment, verify the actual connected target device. See [Codex plan and environment details](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan).

Review the exact parent, changed files, regression evidence, privacy scope and rollback before a push. Use the normal authorized repository route. If a connector only reads, prepare the exact patch and hand it to an authorized write capable task. Read back the remote branch and commit after a write. Distinguish review branch, pull request, merge, release, installation and live verification.

## Safe release

Pin and inspect the base. Implement the smallest compatible correction. Review actual errors as well as success. Use the normal authorized repository and release route, verify the exact remote revision and build artifact, and confirm rollback. Deployment and target acceptance need their own receipts; a staged package is not an installed application.

If a write might have happened but its receipt is missing, inspect the destination before retrying. If the result remains uncertain, hold that effect and continue other ready work. Do not add new permissions just to make a test pass.

## Qwen 4 35B and other routine workers

If an external or local worker is available, qualify it on synthetic work before giving it real data or a write capability. Start with exact formatting, a small known coding answer, bytes and hash verification, an expected failure and return of a precise receipt. A verified deterministic tool is preferable to asking a language model to copy exact bytes. Use a trusted narrow adapter, no raw credentials, no invented tool names and no uncontrolled external authority. Report the actual worker, model revision if known, tool surface, expected and observed result, cost and elapsed time.

Do not assume a specific model is installed, accessible through a Dot or covered by a subscription. For a private local model, the model, license, host and supported tool route need separate verification.

See [delivery workflow](WORKFLOW.md), [request continuity](REQUEST_CONTINUITY.md), [job board](JOB_BOARD.md), [reliability](RELIABILITY.md) and [measurement](MEASUREMENT.md).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
