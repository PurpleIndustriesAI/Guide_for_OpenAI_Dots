---
type: guide
title: Choose models and work together with agents
id: GUIDE45
category: Development
tags: [model_selection, reasoning_effort, astra, sol, qwen, swarm, persistent, usage, acceptance]
status: documented_workflow
---
# Choose models and work together with agents

Think of your AI as a team. You can ask one assistant to handle everyday tasks, another to investigate a hard problem, and a separate reviewer to check the answer. You choose how much effort to spend and what success looks like. Your Dot can help coordinate the team, keep the job moving and verify the result.

You can request a particular model, such as GPT 6.3 Astra, a reasoning level such as Ultra, or several agents working together. Your available choices appear in the model picker or worker settings. If your requested option is missing, your Dot can explain the alternatives. You can request the model and effort in voice or text when you give it a job.

## Table of contents

* [Which model should I choose?](#which-model-should-i-choose)
* [Save your preferred model for each kind of work](#save-your-preferred-model-for-each-kind-of-work)
* [A simple job does not need a large team](#a-simple-job-does-not-need-a-large-team)
* [Change the actual model or effort](#change-the-actual-model-or-effort)
* [When your AI needs a stronger model](#when-your-ai-needs-a-stronger-model)
* [Let a small swarm solve a problem](#let-a-small-swarm-solve-a-problem)
* [Improve a smaller model carefully](#improve-a-smaller-model-carefully)
* [What will the work use?](#what-will-the-work-use)
* [Instructions for the coordinating AI](#instructions-for-the-coordinating-ai)

## Which model should I choose?

Start with the lightest setting that gets a good result. Increase effort when a harder problem needs more time or a separate reviewer.

| Your goal | Suggested choice | First action |
| --- | --- | --- |
| Ask a simple question or draft a short message | Classic chat or available Instant text chat | Give the question and the intended audience. |
| Keep several tasks organized and check results | Your Dot with its direct supported tools | Define the goal, scope and exact expected result. |
| Install a known, reviewed package or make a small routine correction | GPT 6.2 Sol at Low effort if offered | Identify the intended target, package identity, normal setup steps and verification. |
| Investigate a complicated software issue | GPT 6.3 Astra and an independent Astra reviewer | Reproduce the original failure and assign separate investigation and review roles. |
| Qualify a difficult local model or training experiment | GPT 6.3 Astra Ultra if available and appropriate | Establish a fixed baseline and separate held out tests before any change. |
| Follow a small repeated task with exact checks | Local Qwen 4 35B if actually configured and qualified | Give a short procedure, one action at a time, and a deterministic check after each. |
| Complete a complex goal that needs many rounds of revision | GPT 6.3 Astra Persistent mode when offered | State the goal, permitted work, review points, time and stop condition. |

An Ultra setting can use multiple agents, while Persistent mode keeps a supported goal moving across successive steps. These are distinct choices; reasoning effort is fixed while Persistent mode is active. A separate independent reviewer is also useful even when the primary worker is not in Ultra.

## Save your preferred model for each kind of work

You can give your Dot a reusable list of model preferences instead of requesting the same model each time. For example, you may want a careful resume writer and a faster assistant for routine job searches. A preference tells the Dot which available model to try for each job. You can verify its choice in the picker or worker receipt.

Paste a profile like this into your Dot chat and ask it to save the preferences for the named project:

> For my job search, prefer GPT 6.3 Astra for resumes tailored from my confirmed facts and for difficult employer questions. Prefer GPT 6.2 Sol at Low effort when offered for routine searches, permitted application preparation, and straightforward computer use on my selected account. Use direct Dot work where it can complete the task well. Keep application submissions and account creation within the specific permissions I have given. If a preferred model or effort is unavailable, tell me the actual alternative and keep suitable independent work moving. Save this project preference and report the actual model and result in each receipt.

You can use the same pattern for documents, research or software. Name the project, kind of task, model, effort, intended account or target, authorized actions, review requirements, budget and expiry. Select a different model for a difficult task when useful. Check the model and access actually available in the picker or worker receipt. Keep sensitive profile answers in your authorized private record.

| Category | Preference | What to verify |
| --- | --- | --- |
| Tailored resume | GPT 6.3 Astra if available | Confirm each factual claim against the resume and supplied records; inspect the document. |
| Routine job search | GPT 6.2 Sol Low if offered, or direct Dot | Current posting, fit, existing application history and scope. |
| Application preparation or supported computer use | GPT 6.2 Sol Low if offered for routine work | Correct account, fields and intended action; separate preparation from submitted status. |
| Application submission | Only separately authorized scope and supported route | Exact employer receipt; no duplicate after an uncertain action. |

See [instruction packs](PROJECT_INSTRUCTION_PACKS.md), [career intake](CAREER_INTAKE_BY_VOICE.md) and [application workflows](AUTONOMOUS_JOB_APPLICATIONS.md).

## A simple job does not need a large team

Imagine you have your own collection of meme images and want to find them by subject later. Start with direct Dot tools or a qualified small local model. Select only the files you want it to inspect. Ask for a private index with filename, visible subject, category, tags and exact file identity. Review a few known images, then compare their labels with the actual originals. Keep the originals intact. Use a separate creative or research worker only if you need a complex interpretation, new design or difficult source verification.

Try: “Catalog these supplied fictional meme images by subject. Keep the originals intact and give me a searchable index. Verify five sample entries against the images, then report unclear labels for review.” Use that example to start a new collection.

## Change the actual model or effort

**Desktop ChatGPT and Codex:** Open the control below the message box. In Codex, choose the model and reasoning level; if you see a Power slider, open Advanced. Select the model explicitly if you want to stay with it rather than move across a range of models. For routine Sol work choose Low or Light if shown. For Astra Ultra choose it only when it appears and the task benefits from parallel work. The highest setting can be labeled Pro in ChatGPT Work on a Pro plan and Ultra in Codex. Use the actual label offered by your current interface. You can adjust the next turn as your work changes.

**ChatGPT web:** Use the model or reasoning control offered in the composer. You may be able to request subagents, depending on your account. Desktop Codex commands are not web composer commands.

**Codex CLI:** Open an interactive Codex session in your intended authorized project. Enter `/model` to view available choices and select the model and reasoning effort. If the menu offers More reasoning, inspect it for supported Max or Ultra options. The following are documented model IDs:

~~~text
codex -m gpt-6.3-astra
codex -m gpt-6.2-sol
~~~

Use one command to start the chosen session, not both. In a supported CLI session, `/model --reasoning=high` changes effort for the active model if supported. Use `/subagents` to inspect actual agent threads. Check the displayed selection after changing it. The model in a request or filename is not evidence of the loaded model.

**Persistent and Goal modes:** In desktop Settings, General, enable Persistent mode if offered. Return to the Codex composer, select Astra and the infinity control. On supported models, `/persistent` and `/goal` enable Persistent mode in the desktop app. With other compatible models, `/goal` starts ordinary Goal mode. In an interactive Codex CLI session, `/goal` starts Goal mode. State the outcome, scope and acceptance criteria, steer the same job and pause or stop when appropriate. A long running job still has normal permissions and costs.

Official controls checked January 1, 2027: [Models](https://learn.chatgpt.com/docs/models), [Developer commands](https://learn.chatgpt.com/docs/developer-commands), [GPT 6.3 Astra](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra), [Long running work](https://learn.chatgpt.com/docs/long-running-work).

## When your AI needs a stronger model

Sometimes a quick model is ideal for the first pass but struggles with a difficult job. You should not have to notice every mistake yourself. Ask the AI to tell you when it repeatedly misses evidence, misunderstands a drawing, cannot reconcile conflicting sources, fails a known test, or loses track of a complicated task. Let it suggest a better fit and explain why.

A useful message from the AI sounds like this:

> I found the two possible causes. The current model has missed the same geometry check twice. I recommend GPT 6.3 Astra at a higher available reasoning level for the remaining analysis. It may use more of your allowance. I can keep collecting the relevant files while you choose.

Open the model selector in the ChatGPT composer or Codex settings and choose an available model and reasoning level. In an interactive Codex CLI, use `/model` and read the available choices. If the AI can select a model through an authorized worker interface, you can ask it to do so within your approved budget. Verify the choice. See the [official model selection instructions](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) for current controls.

A missing tool, locked account, unavailable file or exhausted allowance is a different problem. Changing models will not grant missing permission or create new evidence. Ask the AI to explain the actual dependency and keep useful independent work moving. Prefer the least expensive model that passes the real acceptance checks.

For a smaller local model, reduce the task to one step, provide exact inputs and expected outputs, and test it. If it cannot achieve the required result after a bounded correction, hand the unresolved evidence to a more capable available model. Carry forward the goal, completed work, source links and original test instead of restarting everything.

## Let a small swarm solve a problem

A swarm is several agents working on separate pieces of one goal. You do not need to create many sessions for every job. A single worker is enough for most simple tasks. For a harder job, ask your Dot or Codex to coordinate a researcher, a writer, and an independent reviewer. The workers return their evidence to the coordinator; they do not all change the same file or act on the same live app.

Try this:

> Fix the export bug in my example app. Use GPT 6.3 Astra for research and source correction if available. Ask a separate eligible worker to review the exact patch and original failing test. Give routine installation to GPT 6.2 Sol at Low effort if it is offered. Keep one writer per file and one native actor. Tell me the actual models used, hashes, positive and negative tests, and what happened when you repeated the original export.

The coordinator can run research and read only checks in parallel, while one writer applies the source edit. The independent reviewer then tests the exact candidate. Install only the reviewed compatible package using the normal authorized route. Retest the original behavior through the intended app entry point. Use a fresh control to check that the correction did not merely memorize the original example.

If the same device or source is needed twice, run those actions in order. If selection, capacity or native access is missing, label that stage and continue suitable independent work. You can ask the Dot to show which workers actually started and their recorded results.

The [official subagent guide](https://learn.chatgpt.com/docs/agent-configuration/subagents) documents eligible ChatGPT and Codex routes. It also explains why multiple model calls may use more tokens.

## Improve a smaller model carefully

A local model can be useful without changing its weights. Start with a clear prompt, deterministic tools, a reliable procedure and a useful test. A difficult qualification can benefit from Astra Ultra and an independent review, but the model selection itself does not train or modify another model.

Try this:

> Use an eligible GPT 6.3 Astra Ultra session to design and review a small model qualification. Run the existing local model on the original authorized tasks first. Record quality, latency and model identity. Improve prompts and tools before attempting training. If training is still justified, identify the exact compatible base checkpoint, licensed training material, held out test data and reversible adapter approach. Keep the base weights unchanged. Compare the new adapter with the baseline on the same tests and fresh unseen tasks, using a separate reviewer. Stop at the agreed resource limit and return the evidence for approval before promoting anything.

A checkpoint is the saved model version. An adapter is a small additional set of parameters that can be removed to restore the base model. A held out test uses examples excluded from training. Do not overwrite weights, download new checkpoints, start paid training or promote an adapter merely because a model was requested. Verify the actual provider, hardware compatibility, authorization, budget and rollback method first. Source changes, tool improvements and adapter training are distinct results. No training run is claimed by this example; see the [measured local model case](AUTOMATION_BOT_CASE_STUDY.md).

## What will the work use?

Direct supported Dot work currently uses its separate Dot allowance rather than the shared ChatGPT and Codex allowance for the relevant plans. A separate Work or Codex task started by the Dot does count. Higher reasoning and subagents can use more model tokens. Local inference can use your own hardware and electricity; external APIs may have separate provider charges.

Review Settings, Usage and any separate provider budget before and after a matched task. A rounded meter may not reveal the actual charge of a small job. Find the plan rules and example measurements in [costs](COST_MINIMIZATION.md) and [usage benchmark](USAGE_BENCHMARK.md). The [official shared allowance guide](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) describes the distinction. The coordinator records the actual route, model, observed meter and unknowns for each worker. It does not assume separate workers are free.

## Instructions for the coordinating AI

Speak up when observed evidence shows that the selected model or effort is inadequate. Identify the failed check, why higher capability may help, a currently available model or setting if verified, the supported way to select it, and the cost or usage implication. Ask before starting extra metered work outside approved scope. Do not silently substitute a model, invent a model identity, or treat tool access as a reasoning problem. Preserve the current job and its evidence, continue safe independent tasks, then retest the original failure after any approved switch.

A saved instruction is not a model selector. Read the saved project preference before dispatching. Record both the requested and actual available model and effort. If selection is unavailable, report it and use the owner-approved alternative.

For Qwen 4 35B and other agents, use a small ordered record: job ID, intended result, actual selected model and effort, surface, owner, source revision, target, permitted effects, expected check, budget and stop condition. Verify availability through the supported selector or provider receipt. If a model or effort is not observed, record unknown.

For ongoing Core Bot and Analyze engineering, follow the [current improvement cycle and routing history](WORKFLOW.md#core-bot-and-analyze-improvement-cycle). Codex remains responsible for necessary native steps until the local worker independently qualifies for that specific capability.

Assign each worker one concrete task and return format. Read only researchers can run in parallel. A writer may edit only its assigned scope. The reviewer uses the exact changed artifact and an independent oracle. Record start and finish time, observed result, evidence hash and untested scope. Verify the destination before marking the job complete. Use the original receipt to resolve uncertainty before a repeat. If the goal is unclear, ask one focused question and continue independent authorized work.

Writing: OpenAI source assistant and Orion (exact model versions unavailable). Orion independently ran the documentation tests. [Section attribution](SECTION_ATTRIBUTION.json).
