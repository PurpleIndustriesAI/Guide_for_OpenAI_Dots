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

## Table of contents

* [Where Dots works well, and where it needs work](#where-dots-works-well-and-where-it-needs-work)
* [Context and usage](#context-and-usage)
* [A repeatable improvement loop](#a-repeatable-improvement-loop)
* [Instructions for AI agents](#instructions-for-ai-agents)
* [Contributors and verification](#contributors-and-verification)

## Where Dots works well, and where it needs work

Dots is useful because it can take responsibility for research, preparation and follow through, including work that continues between messages. In my experience, long conversations have lost important context, task coordination has been uneven, and replies have sometimes sounded mechanical. These are my observations. Product wide failure rates and context capacity remain unmeasured here.

The best replies tell you what happened and what you need to do next. Generic warnings and repeated explanations can make a simple task feel much harder than it is. Some actions need your permission, especially when they involve account security or another person. Necessary approval steps should be easy to understand.

A saved job list helps the Dot stay on track. When a conversation gets too long, the Dot can look up the last result and continue. Reminders help it return to unfinished work without making you explain the same issue again.

For software work, the Dot can test an app and coordinate other AI tools. Astra can investigate and patch the code. Codex can install it on your computer. A smaller local model such as Qwen 4 35B can take on routine work once it has passed the relevant tests. You can see exactly how this works in the [repeatable workflow](WORKFLOW.md).

The easiest way to tell whether the AI improved is to give it the same task before and after a fix. Compare the results, time and cost. Check the actual app rather than relying on a status message.

## Context and usage

Ever spent an hour telling a Dot exactly how you want something done, then watched it ask the same question again? That is one of the more frustrating parts of working with AI. When a conversation gets too long, the system can compact it, meaning it carries forward a shorter summary instead of every detail. Think of it as the AI version of the Alzheimer's joke: it remembers the project but forgets where it put the screwdriver. A saved job list and decision log give it somewhere to look.

Dots, Codex and ordinary ChatGPT handle long work differently:

| Product | What you experience | What helps |
| --- | --- | --- |
| Dots | A long running assistant may carry a summary instead of every earlier detail. It has its own saved memory and can recover relevant records. | Keep one job list with the last verified result and next action. |
| Codex | A coding conversation can be compacted while keeping the same job. Supported clients offer the `/compact` command. | Save the source revision, tests and next step; start a new chat for a different job. |
| ChatGPT Classic | Long conversations can reach their length limit. Memory and chat history can help bring relevant information into another conversation. | Keep the important decisions and recent draft close at hand. |

A recurring failure I want corrected is a first reply that asks for information I have already supplied. The Dot should check the relevant confirmed profile or original authorized source before asking a question. The [memory first intake checklist](MEMORY_FIRST_INTAKE.md) describes the correction and a fictional regression test. This is not a measured product wide failure rate.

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

| Step | What happens |
| --- | --- |
| Decide what should happen | Describe the goal and how you will know it works. |
| Find the problem | Test the app and save what went wrong. |
| Fix it | Ask a worker to change the code and test it. |
| Install the fix | Put the new version on the computer that will use it. |
| Check the outcome | Repeat the original test. |
| Continue | If the problem returns, save the result and repeat the loop. |

## Instructions for AI agents

For Qwen 4 35B: read the existing job record, check the previous attempt and actual destination result, and choose one supported next step. Execute it once, compare the result, save evidence and update the stage. If the effect is unclear, check before repeating. Keep personal context in authorized private storage. Preserve necessary approval and security controls.

## Contributors and verification

Writing: Orion and Astra (exact model versions unavailable). [Section attribution and verification record](SECTION_ATTRIBUTION.json).

Astra summarized the original observations. Orion revised the diagram, checked its appearance and tested the documentation.
