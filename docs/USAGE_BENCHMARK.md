---
type: benchmark
title: Measured Dot, Codex and Classic ChatGPT usage
tags: [benchmark, usage, codex, classic_chatgpt, astra, swarm, recursive_improvement, time, costs, verified_results]
status: initial_measured_observation
---
# Measured Dot, Codex and Classic ChatGPT usage

Is using a Dot to coordinate your software work more economical than doing everything in Codex? We are measuring real work against the visible shared usage meter. The purpose is to show the difference where it can actually be observed, not promise savings that a rounded counter cannot measure.

First paired observation: January 1, 2027 UTC. No private account identifiers, absolute allowance values, credit balance, billing details, local paths or private session identifiers are published. All inputs are fictional.

The purpose is to measure the actual work rather than promise a fixed saving. The account allowance interface displayed rounded percentage points, not a per task bill. The same meter was sampled before and after each run. Other account activity could not be excluded completely, and there was no independent token or per task cost reading. A zero visible change is therefore **not** a finding of zero consumption, unlimited usage, or identical underlying costs.

## Table of contents

* [Actual results](#actual-results)
* [Numeric comparison without synthetic savings](#numeric-comparison-without-synthetic-savings)
* [Reproduce the benchmark](#reproduce-the-benchmark)
* [Plan prices and cost categories](#plan-prices-and-cost-categories)
* [Detailed desktop measurement route](#detailed-desktop-measurement-route)
* [Next measurement: complete comparable delivery cycles](#next-measurement-complete-comparable-delivery-cycles)
* [App refinement use case budgets](#app-refinement-use-case-budgets)
* [Contributors and verification](#contributors-and-verification)

## Actual results

| Route and task | Verified result | Visible shared allowance change | Observed elapsed time |
| --- | --- | --- | --- |
| Direct Dot B01 | Exact JSON answer | 0 percentage points | 0.724 seconds for deterministic computation plus meter read calls |
| Codex B01, GPT 6.2 Sol low | Exact same JSON answer | 0 percentage points | 3.488 seconds for completed native task turn |
| Direct Dot B02 | 7 of 7 independent function controls | 0 percentage points | 0.404 seconds for deterministic execution and a meter read |
| Codex B02, GPT 6.2 Sol low | 7 of 7 independent function controls | 0 percentage points | 8.394 seconds for completed native task turn |
| Classic ChatGPT B01, GPT 6.3 Astra High | Exact same JSON from actual UI readback | 0 percentage points | UI minutes only; precise time not measured |
| Direct Dot coordinator and Astra source loop | Baseline 2 of 7, first patch 6 of 7, corrected patch 7 of 7; final distinct source review passed | 0 percentage points | 65.193 seconds total wall time, including unavailable model attempt, two source versions, two reviews, direct tests and meter checks |

The timings do not share a common measurement boundary: they include different portions of execution, inference, tool reads, or coordination. Do not use them as a speed ranking. The B02 Codex run was a continuation in the same benchmark task rather than a fresh independent session. The loop is a different coding stimulus from B01 and B02 and has no native install. It shows observed rework and correction, not a full production development cost comparison.

The direct Dot route used deterministic local computation within the supported tool surface. For the swarm, requesting GPT 6.3 Astra returned a model availability error. A request for GPT 6.2 Astra low completed source work and independent review; exact served revision was not separately exposed. The failed request and the successful alternative are recorded separately. The result cannot be generalized to every plan, tier, model or swarm.

## Numeric comparison without synthetic savings

| Comparable correctness result | Direct Dot | Other route |
| --- | ---: | ---: |
| B01 exact output | 1 of 1 | Codex 1 of 1; Classic 1 of 1 |
| B02 independent cases | 7 of 7 (100%) | Codex 7 of 7 (100%) |
| B03 source loop controls | 2 of 7 (28.57%) baseline, 6 of 7 (85.71%) first patch, 7 of 7 (100%) final | No parallel comparator |

B03 added five passing controls and improved observed fixture correctness by 71.43 percentage points from baseline to final. It took 65.193 seconds for the recorded whole loop. This is a correctness improvement, not a 71.43% cost saving. Timing: B01 direct compute plus reads 0.724 seconds versus native Codex task 3.488 seconds; B02 direct compute plus read 0.404 seconds versus Codex continuation 8.394 seconds. The different timing boundaries preclude an elapsed time savings estimate. Classic exact time remains unknown.

Each of the six rows in the actual results table showed 0 visible percentage points of shared allowance change. The displayed reading cannot resolve underlying consumption or concurrent activity. No route has an attributable dollar amount or token count here, so both the per task dollar comparison and usage savings percentage remain unknown. No buying credits to resolve this ambiguity.

The subscription price differences are public list prices, not per task costs. Plus $20 versus Pro 100 $100 differs by $80 monthly; Pro 100 versus Pro 200 differs by $100; Pro 200 versus Pro 500 differs by $300. Business monthly Standard $25 and Premium $125 differ by $100 per seat. These are arithmetic comparisons only, not evidence of route equivalence, value or entitlement. Source prices and shared usage guidance were checked again January 1, 2027, using the official links below.

## Reproduce the benchmark

Run on your own authorized account and a disposable fixture. Read the actual shared allowance before each run. Record the time, visible meter resolution, actual selected model and provider, budget, competing account activity if known, result and meter after completion. Do not buy credits or run additional paid jobs just to make a number move.

### B01: exact structured result

Give each tested route the same fictional rows, instructions and output schema. Count IDs by lowercase form. Agreeing duplicates retain their state; conflicting states form a conflict, excluded from the verified, pending and held counts. Count all rows and duplicates.

~~~text
DEMO-A,verified
demo-b,pending
DEMO-A,verified
demo-C,held
DEMO-D,verified
demo-b,pending
demo-E,pending
DEMO-E,verified
demo-f,verified
demo-g,held
demo-G,held
demo-H,pending
~~~

Expected result:

~~~json
{"total_rows":12,"unique_ids":8,"verified":3,"pending":2,"held":2,"conflicts":1,"duplicate_rows":4,"verified_ids":["demo-a","demo-d","demo-f"]}
~~~

### B02: bounded source implementation

Ask for a pure JavaScript function that accepts rows of the form [id, state], validates exactly two elements, permits only nonempty string identifiers composed of ASCII letters, digits, underscores or hyphens, and accepts exactly verified, pending or held. Compare lowercase IDs; conflicts remain conflicts after subsequent repeats. Reject malformed records with TypeError. Return the same fields as B01. No file writes, network, account operations or additional tasks.

The seven checks are: empty list, case conflict that persists after a third row, stable sorted verified IDs with a duplicate and other states, invalid whitespace in an ID, invalid state, excess tuple element, and null rows. Read actual function output with the same independent expected cases. Both tested routes passed all seven.

### B03: recursive source correction

The original small function counted exact identifiers rather than case insensitive identifiers and did not validate IDs. An independent reviewer identified an overbroad first correction that removed surrounding whitespace on meaningful IDs. The source writer corrected it, preserving valid surrounding whitespace while rejecting whitespace only IDs. The parent ran the original, first candidate and corrected candidate against the same seven cases.

* Baseline: 2 of 7 passed.
* First candidate: 6 of 7 passed.
* Reviewed correction: 7 of 7 passed; final independent reviewer predicted all seven correctly.
* Two source variants and two review turns, no deployment or native effect.

In a genuine installation benchmark, add the identical documented build, native test, exact package revision, target version, effect readback, rollback and owner wait for both compared routes. Keep source and target acceptance separate. Do not treat a synthetic pass as a release or an installed improvement.

## Plan prices and cost categories

OpenAI's current published subscription prices in USD, checked against [Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus), [Pro](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers) and [Business](https://help.openai.com/en/articles/8792828-chatgpt-business-overview):

| Plan | Published monthly price | Included shared window |
| --- | ---: | --- |
| Plus | $20 | Five hours and weekly where shared usage applies |
| Pro 100 | $100 | Weekly |
| Pro 200 | $200 | Weekly |
| Pro 500 | $500 | Weekly |
| Business Standard | $25 per seat, or $20 annual equivalent per month | Five hours and weekly |
| Business Premium | $125 per seat, or $100 annual equivalent per month | Weekly |

Taxes, subscriptions, credits, workspace limits, availability, actual models and speed settings are distinct. These prices are not the benchmark account's private billing record or a recommendation to upgrade. Annual Business equivalents require annual billing. A given plan does not promise a fixed number of successful jobs. See [current cost guide](COST_MINIMIZATION.md), [shared usage terms](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits), and [Astra usage factors](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex).

| Execution route | Published usage treatment | Actual measurement scope |
| --- | --- | --- |
| Direct Dot, direct tools and native Dot workers | Current direct Dot work does not reduce the shared allowance; separate Dot limits apply | B01, B02 and B03 observed aggregate change only |
| Classic ChatGPT Instant text | Currently excluded from shared allowance, subject to safeguards | Not separately tested |
| Classic ChatGPT advanced reasoning | Generally consumes shared allowance | B01 only, model and setting verified in UI |
| Codex local and cloud | Work counts against applicable allowance, model, effort and speed affect cost | Local Sol low B01 and B02 only; cloud and other variants not tested |
| Separate ChatGPT Work or Codex task started by Dot | Counts as the separate task route | Policy verified, not assumed to be exempt |
| Optional external API and local model | Separate service billing or actual device resources | No measured local electricity, hardware or provider cost in this run |
| Skydive | Ordinary use counts according to the current rate card | Not separately tested |

Direct Dot work can conserve the shared allowance under current published terms. A larger swarm does not automatically multiply a user's entitlement. Local computing has energy, hardware, time and supervision costs. Account level percentage readings cannot be converted into dollars or tokens without additional attributable data.

## Detailed desktop measurement route

The normal Usage summary and the detailed desktop Analytics view were independently opened using supported graphical computer interactions. The detailed view can show historical model shares, selected time ranges, plan usage history, messages and tool activity; not every view is available on every account. The tested interface showed a historical period with an explicit warning that the usage could be out of date. Keep older history separate from the current allowance read and do not infer individual task cost from a model share.

Use Settings > Usage & billing > Analytics in the Codex desktop surface where available. Under Usage history, select a period and By model; Top chats may show chat lifetime amounts, and credit history is a different metric. Follow [the official personal usage instructions](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex) and [desktop analytics documentation](https://help.openai.com/en/articles/20001478-reviewing-work-and-codex-usage-and-using-personal-analytics-in-chatgpt-desktop). Record detailed raw account observations privately, and publish only anonymized measurements and documented limits.

See the [Recursive Harness Improvement case study](AUTOMATION_BOT_CASE_STUDY.md) for a separate anonymous local model and native tool qualification record. Those distinct tasks are not a timing or cost comparator for B01, B02 or B03.

## Next measurement: complete comparable delivery cycles

For each route select the same fictional task with the identical allowed inputs, tests and real completion criteria. Repeat at least five meaningful tasks with the same allowance window and available models. Capture model and effort, review count, defect count, duration, human wait, native test output and failure. Record before and after usage even when unchanged. Avoid extra work just to move the meter; if values remain rounded or concurrent account activity prevents attribution, report the observed change and uncertainty.

At a later production comparison, test the same source correction, independent review, build and native installation through each qualified route. Compare accepted outcomes only, not raw token speed or incomplete drafts. Calculate a percentage saving only where a nonzero attributable baseline and comparable measured amount exist. The first observations above do not establish a percentage saving.

For recurring operation, preserve the fictional input and the original failed result, exact candidate, independent source test, actual target evidence, elapsed time and correction history. Link [workflow](WORKFLOW.md), [measurement](MEASUREMENT.md), [cost guide](COST_MINIMIZATION.md) and [job ledger](JOB_BOARD.md).

Author: Orion, OpenAI assistant; exact served revision unavailable. Codex model label and effort were read from the completed task; Classic model label and exact answer were read from the native interface. The A3 source author and reviewer were requested on the eligible Astra model; exact served revision was not exposed. No actual credentials, external submissions or production software were changed in this benchmark.

## App refinement use case budgets

See [Voice guided app refinement](VOICE_GUIDED_APP_REFINEMENT.md), [autonomous app refinement](AUTONOMOUS_APP_REFINEMENT.md) and [YouTube acceptance](YOUTUBE_ACCEPTANCE_BATTERY.md) for dated published plan and model rates, scope and explicitly unknown actual task costs.

The [email field placement recipe](EMAIL_COMPOSITION_FIELD_REPAIR.md) has explicit model and cost boundaries and unknown actual task costs.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Orion, OpenAI assistant; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Actual work attribution: B01/B02 direct computation by Orion; Exact Dot model unavailable; deterministic tool execution; B01/B02 Codex by Codex; GPT 6.2 Sol low; B01 Classic by ChatGPT Classic; GPT 6.3 Astra High, native selection; B03 source author and review by Separate source author and independent reviewer; GPT 6.2 Astra low, as recorded in case.
