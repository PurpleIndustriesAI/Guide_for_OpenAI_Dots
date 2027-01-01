---
type: guide
title: Costs and usage
id: GUIDE01
category: Costs
tags: [dots, pricing, usage, skydive, persistent_astra, cost]
status: documentation
---
# Cost minimization and current usage

If you are paying for ChatGPT, you want to know which kinds of AI work consume your shared allowance. Start with the simplest capable tool, then use a separate coding task only when needed. Compare the result you actually receive and the usage you can observe.

Verified against the official documentation on December 31, 2026. Product terms can change.

## Table of contents

* [Direct Dot work and the shared allowance](#direct-dot-work-and-the-shared-allowance)
* [Current plan prices (USD)](#current-plan-prices-usd)
* [GPT 6.3 Astra Persistent mode](#gpt-63-astra-persistent-mode)
* [Skydive and speed scaling](#skydive-and-speed-scaling)
* [Official references](#official-references)
* [Contributors and verification](#contributors-and-verification)

## Direct Dot work and the shared allowance

For the documented shared allowance on Plus, Pro and Business, OpenAI currently excludes work a Dot performs itself. A separate ChatGPT or Codex task initiated by a Dot does count. Direct supported computer use belongs in the first category only when the Dot itself completes the work. The official setup guide explains that local computer work may run in separate Work or Codex tasks; classify those tasks separately. If a session launches another product or service, classify the actual execution route rather than assuming it is exempt.

| Execution route | Shared allowance | Recommended use |
| --- | --- | --- |
| Direct Dot work, including supported direct tools | No current shared allowance deduction | Scope, research, coordination, supported actions, checks and follow through |
| Separate ChatGPT or Codex task | Counts | Complex coding, reasoning or acceptance gaps |
| Independent Astra workers | Depends on actual surface | Parallel investigation and review where genuinely independent |
| Instant text chats | No shared allowance deduction, subject to safeguards | Simple questions and summaries |
| External model API or paid service | Separate provider billing may apply | Only where authorized and useful |
| Normal Skydive | Counts | Interactive desktop assistance where its benefits justify usage |

A zero shared allowance deduction is not zero total cost. The subscription, separate Dot quota, optional services and credits remain distinct. OpenAI has temporarily increased the Plus Dot daily limit; it may change. For eligible Enterprise workspaces the published Dot fee waiver ends January 13, 2027, with billing beginning January 14; delegated work is separately billed. Check current terms and your own eligibility.

## Current plan prices (USD)

| Plan | Monthly billing | Annual equivalent per month | Shared windows |
| --- | ---: | ---: | --- |
| Plus | $20 | Not quoted here | Five hours and weekly where shared usage applies |
| Pro 100 | $100 | Not quoted here | Weekly |
| Pro 200 | $200 | Not quoted here | Weekly |
| Pro 500 | $500 | Not quoted here | Weekly |
| Business Standard | $25 per seat | $20 per seat | Five hours and weekly |
| Business Premium | $125 per seat | $100 per seat | Weekly |

Prices exclude any applicable tax. Annual Business rates require annual billing. Pro tiers differ in included weekly allowance and speed availability; no fixed number of completed jobs is promised. Plus may be sufficient for a coordinator focused workflow if available and adequate. Select a higher tier only for actual measured constraints, required features or workspace needs. Never purchase or renew credits without the appropriate spending authorization. A prompt or saved instruction is not a technical spending cap: OpenAI says a saved instruction cannot add a confirmation before Codex consumes existing credits. Review credit settings and automatic reload separately. Disabling automatic reload does not prevent use of credits already available.

## GPT 6.3 Astra Persistent mode

Persistent mode is useful when you want the model to keep working on a goal without a new prompt after every step. Imagine asking Astra to improve a program until its tests pass, or to refine a visual design as you give feedback. You can put a clear goal, budget and definition of done in the same conversation.

In the ChatGPT desktop app:

1. Open Settings, then General, and turn on Persistent mode if available.
2. Open a Codex chat and select GPT 6.3 Astra in the model picker.
3. Select the infinity symbol beside the reasoning slider.
4. Give it the goal, relevant files or project, constraints and acceptance tests. The supported commands are `/persistent` and `/goal`.
5. Give feedback in the same chat as it works. Pause it when you need to, and check the actual result.

### Costs and which option to choose

Persistent Astra in Codex uses the applicable shared allowance. It may use more tokens than a single normal turn because it performs repeated checks and revisions. While Resting, it uses no model tokens; checking or acting again consumes usage. This is different from a Dot using its own direct tools or native workers within the separate Dot allowance. A separate Work or Codex Astra task uses its normal allowance.

For a routine independent task, I recommend starting with your Dot or a single eligible worker. Use Persistent mode for a difficult goal with enough work to justify the extra usage. In one example from OpenAI's documentation, a visual task took about 25 minutes in Persistent mode and 7 minutes in Ultra mode. That is a published example of elapsed time, not our own benchmark or a dollar cost. There is no measured Persistent mode charge in our current comparison. Check your usage before and after matched tasks.

Official details checked January 1, 2027: [Persistent mode setup](https://learn.chatgpt.com/docs/long-running-work), [GPT 6.3 Astra](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra), [Astra usage](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt). See our [measured usage comparison](USAGE_BENCHMARK.md).

## Skydive and speed scaling

Skydive is the permission based desktop assistant, distinct from direct Dot work. Ordinary Skydive activity uses the shared allowance, including active listening. Stop the session when it is no longer needed. At Default speed, purchased usage costs 50 credits per minute; Fastest on Pro 500 costs 500 credits per minute, calculated per second.

| Duration | Default credits | Fastest credits |
| --- | ---: | ---: |
| 1 minute | 50 | 500 |
| 5 minutes | 250 | 2,500 |
| 15 minutes | 750 | 7,500 |
| 60 minutes | 3,000 | 30,000 |

These are purchased credit examples, not included minutes or US dollar prices, verified from the current rate card. Background listening counts during ordinary sessions; stop the actual session when finished. The temporary holiday offer for eligible Plus and Business Standard users grants up to 60 minutes per seven days at Default speed, separately from Codex limits, with gradual rollout and regional restrictions. It ends January 2, 2027 at 10 AM Pacific; a second allocation is unavailable if the first use is less than seven days before expiry.

When the promotional period ends, eligible accounts without an applicable Pro or Business Premium tier lose promotional Skydive access, even if time remains. Check actual availability before paying for an upgrade.

A larger swarm does not provide a guaranteed usage multiplier or unlimited capacity. Split independent tasks, record each execution surface, avoid duplicate work, and compare verified throughput.

## Official references

* [Shared ChatGPT and Codex allowance](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
* [Dot terms, eligibility and limits](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
* [Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus)
* [Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers)
* [Business seats](https://help.openai.com/en/articles/8792828-chatgpt-business-overview)
* [Credit rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business)
* [API pricing](https://developers.openai.com/api/docs/pricing)
* [Skydive usage](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)
* [Skydive holiday offer](https://help.openai.com/en/articles/20001753-skydive-holiday-promo)

See the [measured usage benchmark](USAGE_BENCHMARK.md) for the separately documented initial observations and their limits. Check your Usage settings before and after comparable trials. If the meter is unavailable, report unknown, not zero. See [measurement](MEASUREMENT.md).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
