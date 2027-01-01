---
type: case_study
title: Recursive Harness Improvement with the Automation Bot Program
tags: [recursive_harness_improvement, automation_bot, qwen, qualification, actual_receipts, source_review, native_acceptance, recursive_improvement, measurement, cost]
status: measured_scope_and_open_qualification
---
# Recursive Harness Improvement with the Automation Bot Program

Can a smaller local AI learn to handle a job it previously failed? This case study shows how changing its surrounding instructions and tools can improve actual results, then uses tests to check whether the change helped. It also explains which measurements are still missing.

Measured engineering case study, January 1, 2027 UTC. The Automation Bot Program is an anonymous local automation development project. The goal is to make a smaller model reliably carry out routine work and eventually qualify it for selected development jobs. This account uses only approved anonymous aggregate observations; original private inputs, logs, host identity and account records are retained separately. A source fixture score, actual model inference result and a verified computer effect are separate kinds of evidence.

## Table of contents

* [What Recursive Harness Improvement means](#what-recursive-harness-improvement-means)
* [What actually happened](#what-actually-happened)
* [What the coordinator did](#what-the-coordinator-did)
* [Reproduce the qualification loop on your own system](#reproduce-the-qualification-loop-on-your-own-system)
* [Measurement and promotion gates](#measurement-and-promotion-gates)
* [Contributors and verification](#contributors-and-verification)

## What Recursive Harness Improvement means

Recursive Harness Improvement is the repeated improvement of prompts, tool contracts, execution guards, deterministic validators, receipts and recovery procedures around a model. Model training or fine tuning is a separate process that updates model parameters using labeled or unlabeled data. This case study records changes to external instructions and tooling, with no actual model weight change. Models with fewer parameters may benefit from smaller steps, explicit inputs, expected output shapes and concrete error handling, but parameter count alone does not predict capability. Test the actual model, tools and task before changing its responsibilities.

## What actually happened

| Observation | Actual measured result | Scope and next action |
| --- | --- | --- |
| Local Qwen reasoning fixture | 2 of 8 expected answers | Native inference on a controlled reasoning input. Preserve the failure and use an independent expected answer oracle. |
| Same thread correction on the original seen input | 8 of 8 final indices and 8 of 8 prefix groups | Observed correction on December 31, 2026; repeated input and prior conversation can influence the score. |
| Earlier unseen transfer input | 3 of 8 final indices despite 8 of 8 prefix groups | Separate native inference. Intermediate arithmetic passed but final decisions regressed on transfer. |
| Distinct local Qwen deduplication task | 7 of 7 expected JSON fields | Native inference through the actual UI. Minute resolution response time only. Repeat with unseen, separate tasks and verify semantic correctness, not just JSON shape. |
| Fresh local Qwen prefix threshold fixture | 8 of 8 expected answers | New fictional input with explicit ordered steps. Last working observation 7.513 seconds after Send; first Finished and exact response readback 27.521 seconds after Send. These are observation times, not measured inference duration. |
| Native tool exercise | Timeout after 120.338 seconds; 3 of 10 data calls failed | Actual interrupt readback observed, original state unchanged. Preserve the timing boundary and inspect the failed tool operations before attempting a new run. |
| Offline deterministic harness | 54 controls | Source or fixture qualification only; not a Qwen inference score or an actual native job. |
| Separate offline regression harness | 73 controls | Separate fixture coverage. Do not combine with native successes or treat the count as a model score. |
| Public B03 source correction loop | 2 of 7, then 6 of 7, then 7 of 7; 65.193 seconds for the whole observed loop | Actual source tests and independent review. No native installation in this loop. See [measured benchmark](USAGE_BENCHMARK.md#b03-recursive-source-correction). |
| Latest local resource observation | Process and Windows GPU samples available; NVML collection failed | The missing measurement remains unknown. No new model inference or weight edits were performed during this observation. |

The original 2 of 8 baseline, seen correction 8 of 8, earlier unseen transfer 3 of 8 and latest different fresh fixture 8 of 8 are an evidence ladder, not a controlled improvement delta. The original exposed code indentation failed parsing, but accessibility text capture may have normalized it; the model syntax failure itself was not established. For a controlled comparison, retain the same unseen test bank, start clean sessions with identical settings, change one harness variable and compare independent expected answers. Report repeats and transfer tasks separately. The timeout, source controls and source loop likewise measure different execution boundaries. The model has not been promoted to unrestricted automation or development work.

### Fresh eight case reasoning acceptance

A new empty local UI thread was used with Qwen selected, and the exact intended prompt value was read back before the single Send. The model selection was directly observed in the native interface; the underlying provider runtime and exact loaded model artifact were not independently attested by this UI test. A prelaunch input parser error was corrected without sending anything. The minimized UI could not switch normally, so the ordinary restore action was used before proceeding. No external application effect occurred. The supplied public fictional task was to start the running total at zero, visit each integer from left to right, add it, and immediately compare total against the target. Return the zero based index of the first element where total meets or exceeds target. Return negative one for no match or an empty list. Never test an empty prefix. Require an exact JSON array and no external tools or actions.

The actual eight cases, each containing an array and target, were:

~~~json
[[[2,-4,5],3],[[4,-8,6,1],4],[[-3,1,5],0],[[],0],[[1,1,1],3],[[3,-1,-1],4],[[-2,-2,-2],-3],[[0,0,0],1]]
~~~

The independent deterministic oracle computes the first matching index directly from the input. The independently checked model response was:

~~~json
[2,0,2,-1,2,-1,0,-1]
~~~

The first Finished observation with the exact response was at 27.521 seconds after Send; the preceding last working observation was at 7.513 seconds. These observations bracket completion but do not measure pure inference latency. The visible rounded shared allowance delta was zero percentage points for this particular observation; attributable usage and cost remain unknown. No weight edits occurred. The result is eight of eight on a fresh fictional task with explicit steps, distinct from the earlier two of eight input. It does not establish that weights improved or that changing the instructions alone caused the difference.

## What the coordinator did

| Role | Responsibility and observed boundary |
| --- | --- |
| Dot | Coordinate one exact job, retain results, use supported direct acceptance and reconcile uncertain effects. |
| Astra | Reproduce failures, write the smallest source correction and independently review using a separate worker. |
| Codex | Implement and install on the actual target when that native step is authorized and needed. |
| Local Qwen | Run bounded inference and routine supported tasks; each capability must qualify separately. |
| Classic ChatGPT | A distinct comparison route when the same input and output can be tested. |
| ChatGPT Work | Use for suitable independent cloud research and document work when the route is supported; no separate Work execution timing was measured in this case. |

The public B01 and B02 benchmark documents actual comparison results from Direct Dot and Codex; B01 also has an actual Classic UI result. Do not use those controls as a claimed local Qwen timing or cost comparison. The earlier matched public runs displayed zero visible percentage points of shared allowance change. The meter was rounded and concurrent activity could not be excluded. There is no attributable task cost or percentage saving here. See [the exact earlier measurements](USAGE_BENCHMARK.md) rather than purchasing more usage to make a reading change.

## Reproduce the qualification loop on your own system

1. **Assign one task.** Record the task ID, model and version, selected device, tool route, authorized input, expected result and what counts as accepted. Keep the original prompt and source privately when they contain real work. Use a fictional equivalent for public fixtures.
2. **Run one bounded baseline.** Capture model outputs separately from actual tool calls. For a reasoning task, compute the independent expected answer using a deterministic oracle. For a tool action, compare exact destination state before and after the action. Measure elapsed time at the same boundary for future tests. A response string, tool invocation and successful effect are separate observations.
3. **Preserve the failure.** Record the actual error category, failed inputs, expected and observed values, elapsed time, model and attempted tool. If a timeout or partial completion occurs, stop new effects, request a normal interrupt and verify the actual return or state. Never replay an uncertain action automatically.
4. **Correct the smallest component.** Give Astra the exact reproducible input and source revision with the original failing assertion. Determine whether the defect lies in the deterministic tool adapter, execution harness, prompt contract or the model output. Use source tests for deterministic state, retries, timeouts and receipts. The source writer does not decide its own promotion.
5. **Independent review.** Assign a new reviewer the original regression and exact candidate, preserve passing controls and add fresh adversarial checks. Verify the candidate identity and rollback. Use one normal authorized source review and release route.
6. **Apply and accept.** If the reviewed change concerns runtime behavior, have Codex or a qualified local worker install the exact compatible candidate on an approved target. Use the same original input through the actual entry point and independently verify the observed outcome. Hold unsupported or unverified effects, even after source tests pass.
7. **Repeat responsibly.** Compare the same task, same scope, same independent oracle and comparable timing boundary. Add unseen tasks to test transfer. Move only accepted capabilities to a routine queue. Keep one attempt in flight for a potentially consequential effect and reconcile the previous attempt before another.

### Local Qwen instructions

Give the model one concrete task with the exact target, allowed action, known input, expected output contract and timeout. Use deterministic checks whenever possible. For example, provide a synthetic short record set with agreeing and conflicting duplicates; require a structured answer and compare each field using a separately written oracle. Then use a different unseen record set, not a repeated prompt scored from memory. The [public B01 exercise](USAGE_BENCHMARK.md#b01-exact-structured-result) is a separate reusable example, not the private task that produced the 7 of 7 result above.

~~~text
Perform only the stated task with the authorized route. Report your actual
model and tool, the exact result and any missing evidence. Do not invent
an available tool or a successful effect. If the action times out or the
destination is uncertain, stop and report the last verified state. Do not
repeat the effect. Return the exact answer for independent checking.
~~~

For software work, include the smallest patch, original tests, exact rollback and source receipt. Request actual target testing only after separate source review. Do not hand the model credentials, unrestricted browser access or broad device authority just to increase its score.

### Instruction scaling example

A frontier model might handle the concise instruction below when the task contract and available tools are already established. For a local Qwen worker, spell out the same contract and reduce unnecessary decisions. Both prompts are proposed teaching examples, not additional observed inference runs.

~~~text
Compare the supplied rows by case insensitive ID. Count duplicates,
preserve conflicting states, and return the requested structured summary.
~~~

~~~text
Read only the supplied array. Every row must have exactly two strings:
identifier and state. State must be verified, pending or held.
1. Reject a malformed row with the documented error. Do not guess.
2. Convert the identifier to its lowercase comparison form.
3. Count all rows and repeats. Keep an agreeing duplicate once.
4. Mark a conflicting state as conflict and leave it outside the other
   state totals. Later repeats must not undo the conflict.
5. Return only the exact JSON fields required by the supplied schema.
Example: ID Alpha verified, alpha verified gives one verified ID and
one duplicate. Alpha verified, alpha held gives one conflict.
If a tool is unavailable, report the error and stop. Perform one job only.
~~~

Verify the output using an independent deterministic oracle that checks each field and each conflict. Compare both instruction variants with the same fictional input, the same model and a separate unseen battery before reporting an improvement. The previously observed 7 of 7 JSON fields are real for one distinct deduplication task, not a measured result of this proposed instruction comparison.

## Measurement and promotion gates

Keep the [machine readable case receipt](AUTOMATION_BOT_CASE_STUDY.json) and private task ledger aligned. For each new attempt retain the following fields: model and provider identity, observed version, task family, input and expected answer references, mode, stage, outcome, elapsed time and timing boundary, exact source or runtime candidate, tool effects, uncertainty, reviewer, rollback, and next authorized step. Publish only approved anonymous aggregates.

A source change can improve a deterministic harness without changing the local model. Prompt and tool corrections are different from model weight tuning. No weights were edited in the observations above. Actual weight tuning would be a separate proposal requiring a verified trainable checkpoint and lineage, available compute, owner scope, a training split and untouched held out battery, reproducible evaluation, exact rollback and independent evidence of real improvement. Do not promote a candidate merely for passing the cases it saw during correction.

Use a bounded native test queue after the owner authorizes the target and the model has shown the required safe tool use. Qualify repeated verified real tasks before moving beyond narrow routine jobs. Avoid arbitrary concurrent work, broad permission changes and additional metered experiments that do not advance acceptance. Record lack of coverage or a failed tool probe as a precise next action.

See [workflow](WORKFLOW.md), [measurement](MEASUREMENT.md), [reliability](RELIABILITY.md), [job ledger](JOB_BOARD.md) and [usage benchmark](USAGE_BENCHMARK.md). Author: Astra source writer, exact served model unavailable. The underlying anonymous observations were supplied by Orion from verified private receipts; this public source work did not repeat native inference or run new metered work.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Actual work attribution: native reasoning trials by local Qwen as observed in the UI, coordinated and checked by Orion. Offline source corrections by Astra workers, exact served variant unavailable.
