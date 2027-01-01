---
type: guide
title: Measure cost per verified outcome
id: GUIDE06
category: Measurement
tags: [benchmarks, cost, worksheet]
status: documentation
---
# Measure cost per verified outcome

When comparing two ways of using AI, count finished results, not just how many messages or tokens you used. For example, compare the time and visible allowance change needed to fix the same broken feature, including any retries and final testing.

The direct Dot shared allowance deduction is currently zero under the published terms. This is a route classification, not an account measurement or a claim about separate charges. A separately launched Astra, ChatGPT or Codex task must be classified by its actual product and meter.

## Table of contents

* [Equal scope example](#equal-scope-example)
* [Classify a computer task by actual route](#classify-a-computer-task-by-actual-route)
* [How to measure fairly](#how-to-measure-fairly)
* [Dated app refinement use cases](#dated-app-refinement-use-cases)
* [Contributors and verification](#contributors-and-verification)

## Equal scope example

All four routes must deliver the same feature, regression tests, documentation, independent review and verified release. The following numbers are fictional purchased credit equivalents for comparison only. They are not measured usage or a quote for an included plan.

| Route | Shared credit equivalent | Assumed separately metered work |
| --- | ---: | --- |
| Fully direct Dot | 0 | None; all acceptance requirements must actually pass |
| Direct Dot plus one delegated acceptance task | 9.10 | Acceptance 9.10 |
| Direct Dot plus delegated build, review and acceptance | 17.68 | Build 5.55 + review 3.03 + acceptance 9.10 |
| Entire feature in Codex | 17.15 | All stages 17.15 |

Under those hypothetical values, the hybrid with only a delegated acceptance task saves 8.05 credit equivalents (46.9%) relative to the entire Codex route. But delegation of all three stages costs 0.53 more than the direct Codex example. A separate 6.55 retry raises that staged route to 24.23. A fully direct route only qualifies if its actual capabilities meet the same acceptance scope; otherwise hold or escalate. Unknown and separate costs can change the result.

## Classify a computer task by actual route

Record whether the Dot performed direct supported work itself or launched a separate Work or Codex task. A selected computer, browser operation, successful file write or agent name alone does not establish billing. Inspect the actual task and available Usage readings. Compare equivalent verified outcomes, not call counts.

## How to measure fairly

1. Start with the same base, workload, permitted scope, retry budget and acceptance tests.
2. Record execution surface, model and speed, stage, observed usage, separate tool charges and wall time.
3. Separate included allowance from purchased credits and API dollar prices. Never turn an allowance percentage into a fixed job count.
4. Ensure parent and child meters do not overlap. If coverage is unclear, mark unknown.
5. Include failed attempts, review, publication, acceptance and rework once. Compare equal accepted artifact content and output. Report missing visibility separately.
6. Calculate total costs divided by verified outcomes only when both are available and comparable; otherwise report the unknown or not applicable value.

See the [measured usage benchmark](USAGE_BENCHMARK.md) for initial observations with different timing boundaries and a rounded usage meter. Use [worksheet](Usage_Trial_Worksheet.csv) for a blank trial record. Report median and P90 completion time, pass rate, duplicate effects and total attempts alongside cost. Do not manufacture savings by skipping verification.

[Official allowance treatment](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) | [Credit rates](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)

[Recursive Harness Improvement case study](AUTOMATION_BOT_CASE_STUDY.md) distinguishes actual local inference, tool effect, timeout, independent source controls, resource sampling and separate model weight tuning.

## Dated app refinement use cases

The [machine readable case register](APP_REFINEMENT_CASES.json) separates proposed live voice and autonomous workflows, measured Qwen and browser fixture observations, and a proposed YouTube battery. Record UTC timing boundaries, actual model and costs only where attributable.

The [email draft recipe](EMAIL_COMPOSITION_FIELD_REPAIR.md) requires four exact fields and zero fixture sends.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
