---
type: guide
title: Autonomous app refinement
tags: [autonomy, deterministic_oracle, recursive_harness_improvement, qwen, cost, acceptance]
status: documented_workflow
---
# Autonomous app refinement

Suppose an app keeps breaking in the same way and you want the AI to fix it while you do something else. Give your Dot a clear goal and a test it can repeat. It can coordinate research, fixes and review, then check whether the original problem is gone.

**Use case AU01.** A Dot can coordinate the same positive development goal without a live call. Explain what success looks like and choose the app to test. The developer uses a small test example and checks the real result separately. This is a proposed workflow, not a report of a new unattended app run.

Product sources checked January 1, 2027 at 05:41 UTC. Review current client, model availability, account limits and device permissions before beginning. See [Dots overview](https://learn.chatgpt.com/docs/dots) and [Computer Use](https://learn.chatgpt.com/docs/computer-use).

## Table of contents

* [Immediate user prompt](#immediate-user-prompt)
* [Human setup and first task](#human-setup-and-first-task)
* [Real observation and how to interpret it](#real-observation-and-how-to-interpret-it)
* [A positive browser fixture result from a separate observed correction](#a-positive-browser-fixture-result-from-a-separate-observed-correction)
* [Products, models and cost](#products-models-and-cost)
* [Qwen and repeated acceptance](#qwen-and-repeated-acceptance)
* [Contributors and verification](#contributors-and-verification)

## Immediate user prompt

> Improve the selected test app so the agreed positive goal passes. Use the exact original failure, one writer, a separate reviewer, and an unseen control. Verify the actual target and bring back the changed source, test receipt, timing and next action.

Your role: define the authorized target, expected behavior and budget, then review the evidence. Expected result: independently verified before and after behavior, with native acceptance separate from source acceptance.

## Human setup and first task

1. Choose a project with a reproducible issue. Provide its exact revision, intended target, scope, authorized effects and stop conditions. Use a harmless local fixture before a real app effect.
2. Give the Dot one concrete positive outcome. Define the expected and prohibited states with a deterministic oracle. Pick a timed budget rather than an unlimited loop.
3. Establish a single source writer, independent reviewer and native actor. Assign different nonconflicting work in parallel when useful. If multiple workers need the same file or device, serialize them.
4. Observe the baseline before applying a correction. Preserve the failing case and the positive unchanged controls. Use exact artifact identity and ordinary review and deployment channels.
5. Apply the smallest reviewed correction, verify its changed bytes, and rerun the original case through the intended entry point. Run a separate unseen case for transfer. Read back the actual state and close only the verified capability.

Example: a fictional dashboard accepts an integer list and should display the first position where its running total reaches a given target. Use an independent oracle and exact output fields. Preserve the old wrong result and keep the underlying application controls intact. The source worker cannot grade its own patch or promote it without separate evidence.

~~~text
Start at the pinned project revision. Run the exact baseline fixture.
Record expected and observed results and timing scope.
If a check fails, isolate its source and assign the smallest correction.
A separate reviewer runs the same negative test plus an unseen case.
One writer only. Read back changed bytes and verify exact revision.
Apply only the reviewed compatible change to the authorized target.
Repeat the original test. If the result or effect is uncertain, reconcile
the original attempt before doing anything again. Return a terminal receipt.
~~~

## Real observation and how to interpret it

The existing [Automation Bot Program case study](AUTOMATION_BOT_CASE_STUDY.md) already reports local Qwen inference. The earlier distinct reasoning fixture passed 2 of 8 and a separate deduplication task passed 7 of 7 expected JSON fields. A fresh fictional prefix threshold fixture with explicit ordered steps passed 8 of 8. The last working observation was 7.513 seconds after Send and the first Finished observation with exact readback was 27.521 seconds after Send. These are observed UI boundaries, not pure inference latency. No new inference was run for AU01.

The earlier and fresh reasoning inputs differ. Do not attribute the score difference to a single prompt or harness change or to altered model weights. Loaded provider identity was not independently attested by the observed UI selection. The rounded shared allowance meter displayed zero percentage point change for the fresh observation; attributable cost remains unknown. The exact [machine readable observation](AUTOMATION_BOT_CASE_STUDY.json) contains the original fictional cases and oracle. Actual native effects, deployment, source controls and inference results remain separate.

To establish improvement, rerun the same original input with the same model and provider version, matched timing boundary and an independent oracle, then qualify a fresh unseen task. Keep all prior failures. The public case and prior source measurements are useful evidence, not permission to claim that the next model or worker is qualified.

## A positive browser fixture result from a separate observed correction

A separate public application draft UI was tested through a source event harness. The original witness had 3 failures and 2 passes. The reviewed correction passed all 5 original controls and 5 new independent controller controls. Combined source checks reported 305 passes plus 8 gallery controls. The first actual Playwright browser attempt timed out after 41.232 seconds before the first text field was ready. A separate actual sandboxed Chrome fixture with explicit page and module readiness passed create, edit, version save, restore, import, mobile and clear behavior in 5.867 seconds; six local gallery links passed in 3.491 seconds. These independent reported observations show how a source correction and actual browser fixture can validate behavior. They are not a controlled latency comparison, installed product acceptance or a result of a voice call. The original browser readiness test correction remains a separate item. Underlying observation dates and exact model versions were not separately supplied for this anonymous aggregate; review recorded January 1, 2027 UTC.

## Products, models and cost

Published US monthly prices checked January 1, 2027: Plus $20, Pro 100 $100, Pro 200 $200 and Pro 500 $500. [Plus details](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus), [Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers), [pricing](https://chatgpt.com/pricing/). These rates are subscription prices, not measured per task costs.

| Route | Model and usage |
| --- | --- |
| Direct Dot text coordination and readback | Record the observed serving model or unknown. Eligible Pro and Business Premium Dot conversations do not count against shared ChatGPT limits per the [Dots policy](https://learn.chatgpt.com/docs/dots); separate delegated tasks do. Account deeper work limits remain applicable. |
| Source and independent review | Eligible GPT-6.3 Astra in Work or Codex, Standard purchased credit prices per million tokens: 200 input, 10 cached input, 1000 output. Additional agents contribute their own usage. |
| Native source implementation and UI acceptance | Eligible GPT-6.2 Sol in Codex, Standard purchased credit prices: 50 input, 2.5 cached input, 250 output per million tokens. Native desktop must be available and authorized. |
| Local inference worker | Qwen 4 35B as selected if available, exact runtime identity recorded when independently verified. Existing local compute has hardware, power and time costs. If a hosted provider is involved, use its actual current rate. No local cost measurement was supplied. |
| Optional ordinary Voice comparison | Eligible Live 1.2, shared usage can apply. Desktop Voice paid with eligible credits costs 1.25 credits per connected minute, with separate task usage possible. This autonomous path needs no call. |

Use [official rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) and [Voice limits](https://help.openai.com/en/articles/20001274-chatgpt-voice). Check Settings > Usage; Plus shared usage rolling out with five hour and weekly limits, Pro weekly. Actual credit and elapsed cost for the proposed AU01 case are unknown. Do not start paid experiments, expand permissions or buy credits merely to make the meter change.

## Qwen and repeated acceptance

Provide the exact input, one target, a short step sequence, output schema, independent expected result and a clear timeout. For a UI task give one control per step and a readback before the next. For software return the original failing test, exact patch, unchanged control, separate reviewer and normal rollback. Keep only one in flight attempt for a consequential operation and do not retry uncertain results.

Preserve one immutable receipt per attempt: UTC start and finish, model and tool, source revision, fixture hash, expected and observed result, elapsed boundary, actual effect, reviewer, next action and usage evidence. A source improvement is not model weight training. If native acceptance fails, record the exact missing behavior and run the bounded correction loop. If a prerequisite is unavailable, preserve the last verified state and continue independent authorized work.

Source writer: OpenAI assistant, exact served variant unavailable. See [Voice guided alternative](VOICE_GUIDED_APP_REFINEMENT.md) and [YouTube acceptance battery](YOUTUBE_ACCEPTANCE_BATTERY.md).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: OpenAI assistant; exact served model and worker label unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
