---
title: Single deliverable sessions and compact receipts
category: Operations
tags: [dots, astra, codex, computer_use, experiments, github, cost_minimization, job_ledger, receipt, verification, qwen]
author_model: Astra / OpenAI assistant; exact served model unavailable
status: practical source guide
---

# Single deliverable sessions and compact receipts

Spend attention and shared usage on the result, not on repeating context. One session owns one distinct deliverable, such as a reviewed fix, an exact portable release package, or one target environment acceptance. A new unrelated deliverable gets a fresh Codex session when Codex is genuinely needed. Continue the same session for a correction to its own deliverable, unless its context or authority has become unusable. Keep one accountable writer for overlapping files and one native operator for overlapping effects. A shorter clean session is not automatically cheaper; measure verified output rather than context length alone.

## Which worker should do what?

| Worker or route | Best use | Required evidence |
| --- | --- | --- |
| Dots directly | Scope, inspect authorized computer state, test a small reversible experiment, reproduce a defect, verify a receipt and advance the ledger. | Actual execution surface, expected/observed result, duration and next action. |
| Astra | Research, isolate the cause, change exact GitHub source, run portable tests, build and package in cloud, and provide independent review. Use separate workers for conflicting author/reviewer roles. | Base and candidate revision, scoped diff, tests, reviewed artifact digest, compatibility and rollback. |
| Codex | One scoped implementation or native install/acceptance deliverable requiring the demonstrated local capability. | Target, exact artifact, actual entry point, verified result and rollback or precise blocker. |
| Validated routine worker or deterministic tool | Repeat already proven bounded operations or tests with matching scope. | Exact input, execution receipt and independent destination readback. |

Use supported direct computer tools when the Dot itself can complete the experiment or verification. Do not start a coding session simply to relay messages, inspect a readily available status or reproduce a portable test. If a native session is needed, give it the exact reviewed artifact and minimum relevant context, not the entire discussion. GitHub records source and review; its use alone does not determine billing. Read current terms and the actual meter: [shared allowance guidance](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits). See the [cost guide](COST_MINIMIZATION.md). A shorter prompt, fresh session, direct computer use or swarm is not a measured savings claim. Keep direct work, metered delegation and third party charges separate; mark unavailable measurement unknown.

## Compact dispatch template

Aim for roughly 150 to 250 words for a normal native or coding handoff, often less for a routine step. This is a writing target, not a service quota. Attach the full specification and exact evidence separately, and use stable references that the recipient can actually open. Never omit an important authorization or acceptance requirement just to hit the word target.

```text
JOB: [stable ID] | ATTEMPT: [unique ID] | OWNER: [one worker]
DELIVERABLE: [one observable outcome]
TARGET: [authorized workspace/device/account scope]
BASE / ARTIFACT: [revision, approved digest, size, reference]
SCOPE: [allowed change, preserved behavior, forbidden side effects]
STEPS: [minimum supported action, tests, rollback if needed]
ACCEPT when: [actual entry point, expected result, independently verified readback]
EVIDENCE: [spec, exact fixture, prior result, review and rollback references]
STOP: [unknown effects, mismatched revision, budget or approval gap]
RETURN: terminal receipt immediately on success, failure or hold.
```

A correction uses the same job ID and a new attempt ID, references the original receipt and adds only the new failure, revised exact candidate and regression check. Do not replay an uncertain write or route around a denial.

## Compact receipt template

Aim for roughly 100 to 150 words, shorter if the evidence is simple. Keep full logs, screenshots, raw test output and source manifests in their separately authorized location, not in repeated messages. Redact secrets and private data. The receipt is a summary of observations, not a permission or a guarantee.

```text
JOB / ATTEMPT: [same IDs] | TARGET: [verified identity]
STAGE: [reviewed / tested / published / installed / accepted / held]
EXPECTED / ACTUAL: [specific observed result]
SOURCE / ARTIFACT: [exact revision and digest, evidence reference]
TESTS: [actual entry point, pass/fail/skip, duration, environment]
EFFECT: [none / confirmed / unknown]; [destination receipt or reference]
ROLLBACK: [verified reference or remaining prerequisite]
NEXT: [single concrete action, responsible owner, exact blocker if held]
USAGE: [actual route and measured value or unknown]
```

Record timestamps for acknowledgement, start, test, publication, installation and acceptance separately. A staged package, a successful source test or a worker acknowledgement is not native acceptance.

## One ledger, recursive correction and verification

Keep one authoritative record per intended effect with category, tags, job and attempt IDs, responsible owner, source and artifact pins, evidence links, current stage, last verified milestone, next action and stop condition. Append receipts, do not duplicate jobs. Keep detailed evidence separate so a new session receives the exact relevant slice. Reconcile the original worker and destination before dispatching a retry. If the actual acceptance fails, return the specific red case to the source author; independently review the smallest correction, rerun the original and existing regressions, verify the resulting artifact and retest the intended system. Continue independent authorized experiments while a dependency is held. Close only on the agreed outcome or record the precise remaining prerequisite.

## Qwen 4 35B implementation guidance

Use typed job IDs, attempt IDs, explicit state transitions, exact evidence references and deterministic validation for receipt matching, duplicate prevention and source/artifact integrity. Do not infer installation or authority from a model response. Preserve unknown outcomes, stop rules, privacy and rollback. Never run a real action simply to fill a status gap. A fresh session is a context choice, not a new permission, budget or completion event.
