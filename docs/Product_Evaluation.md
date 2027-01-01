---
type: guide
title: A candid evaluation of Dots
id: GUIDE25
category: Reliability
tags: [product_evaluation, orchestration, context, receipts, Qwen4, security]
status: documentation
---
# A candid evaluation of Dots

Dots can help you look after projects rather than just answer one question at a time. Like any developing product, it also has frustrating limitations. This page explains what to expect and practical ways to get better results.

![The Dot coordinates the improvement loop: user goal, live tests, Codex source diagnosis, Astra GitHub patch, Codex installation, live retest and repeat](Orchestration.svg)

## Where Dots works well, and where it needs work

Dots is useful because it can take responsibility for research, preparation and follow through, including work that continues between messages. In repeated owner reported use, however, long conversations have lost important context, task coordination has been uneven, and replies have sometimes sounded mechanical. These are experience reports, not measured product wide failure rates or a published context capacity.

A useful response should sound like a person: lead with the outcome, name the actual blocker if there is one, and avoid repeating boilerplate. A restriction that adds friction without serving the requested goal should be investigated and corrected when supported. Necessary approval, privacy, account security and permissions remain in place. A more capable assistant makes those boundaries clear rather than attempting to bypass them.

The quickest improvement is to give the assistant a durable job record, a small set of clear instructions, and an independent way to verify results. When a conversation compacts, retrieve the existing record and resume the original attempt. When something genuinely needs a later check, use a supported schedule or an authorized local reminder, rather than expecting the model to remember on its own. The record and reminder are complementary, not competing schedulers.

For software work, independent cloud research and review, a qualified local worker, and a supported computer adapter can share the same goal and evidence. Model choice, available context, enabled tools, account limits, computer availability and permissions determine what each route can actually do. A smaller local model such as Qwen 4 35B benefits from short typed requests, deterministic steps and precise readback. It still needs qualification for the intended action. Astra workers can research or review when available. Codex or another qualified worker may implement and test on the intended device with authorized tools. The Dot can perform direct supported checks when they meet the actual acceptance requirements. These worker labels illustrate responsibility allocation, not guaranteed model access or cost. A worker report is not completion until the effect is verified.

Measure the same task before and after a correction: successful outcomes, missed requirements, duplicate effects, time to verified result and resource cost. Keep the original failure, patch the smallest cause, test independently, and repeat only a safe and authorized next step. Unknown effects must be reconciled before another attempt. Do not keep workers busy merely to create activity.

## Context and usage

Ever spent an hour telling a Dot exactly how you want something done, then watched it ask the same question again? That is one of the more frustrating parts of working with AI. When a conversation gets too long, the system can compact it, meaning it carries forward a shorter summary instead of every detail. Think of it as the AI version of the Alzheimer's joke: it remembers the project but forgets where it put the screwdriver. A saved job list and decision log give it somewhere to look.

Dots, Codex and ordinary ChatGPT handle long work differently:

| Product | What you experience | What helps |
| --- | --- | --- |
| Dots | A long running assistant may carry a summary instead of every earlier detail. It has its own saved memory and can recover relevant records. | Keep one job list with the last verified result and next action. |
| Codex | A coding conversation can be compacted while keeping the same job. Supported clients offer the `/compact` command. | Save the source revision, tests and next step; start a new chat for a different job. |
| ChatGPT Classic | Long conversations can reach their length limit. Memory and chat history can help bring relevant information into another conversation. | Keep the important decisions and recent draft close at hand. |

A context window is the text and other information the model can work with at a particular moment. It is different from account usage or saved memory. A Dot may remember the subject but lose an exact requirement during a long project. The [context recovery guide](CONTEXT_CONTINUITY.md) explains how to keep work moving.

Direct Dot work has a separate limit from the shared ChatGPT and Codex allowance. A separate Work or Codex task can consume that allowance. That makes the Dot useful for coordinating research and tests while reserving Codex for the work that needs it. Plan availability and limits change; see the [cost guide](COST_MINIMIZATION.md) and [measured results](USAGE_BENCHMARK.md).

Official references checked December 31, 2026:
* [Getting started with your Dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
* [Shared usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
* [Privacy, security and safety](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
* [ChatGPT memory](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)
* [Conversation length](https://help.openai.com/en/articles/20001639-why-does-chatgpt-say-context-window-full-or-chat-memory-full)
* [Codex chat best practices](https://learn.chatgpt.com/guides/best-practices)

## A repeatable improvement loop

| Stage | Evidence to retain |
| --- | --- |
| Goal and scope | One job ID, target, approval and accepted outcome |
| Current evidence | Source revision, model, worker, time and original attempt |
| Correction | Small reviewed source delta, tests and rollback |
| Delivery | Actual installed artifact or destination receipt |
| Acceptance | Independent readback of the requested effect |
| Recovery | Resume the original attempt or hold uncertain effects |

For Qwen 4 35B: open the one authorized record; check the existing attempt and destination receipt; select the next supported operation; execute once; compare the actual result; save the correction and exact stage; stop on uncertainty or denial. Do not infer missing permissions, telemetry, model identity or completion. Keep personal context in an authorized private store.

Model attribution: owner observations summarized by Astra, an OpenAI assistant. Exact served model is unavailable. Official documentation is OpenAI source material; diagram and prose are original. Source checks are documentation checks, not native deployment.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Actual work attribution: Original owner observations and product evaluation by Astra source writer; Astra exact served variant unavailable; SVG revisions and visual check by Orion; Exact served model unavailable.
