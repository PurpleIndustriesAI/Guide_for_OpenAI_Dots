# Guide for OpenAI Dots

A practical, independent handbook for giving a personal AI assistant useful work, following it through, and checking the result.

Start with one real task. You do not need a swarm, a special prompt or a complicated setup.

> Check my connected calendar tomorrow morning. Tell me what changed, flag any conflicts and give me the links to the events. Do not edit anything.

Review the saved task and the first result. Once it works, add another responsibility.

Most guides begin with an explanation for people and practical examples. Detailed instructions for Dots, coding agents and smaller models follow. See the [reading order audit](docs/HUMAN_FIRST_AUDIT.json) for the guide maintenance standard.

## Table of contents

| Topic | Start here |
| --- | --- |
| New to AI | [Website or desktop app](#website-or-desktop-app), [beginner quick start](docs/BEGINNER_QUICK_START.md), [connect computers and apps](docs/COMPUTERS_AND_PERMISSIONS.md) |
| Give AI more independence | [Manual approval versus autonomy](docs/AUTONOMY_AND_APPROVALS.md), [reminders and scheduling](docs/EXTERNAL_REMINDERS.md), [job board](docs/JOB_BOARD.md) |
| Build and improve software | [Repeated tests and improvement](#make-your-ai-and-software-better-through-repeated-tests-recursive-harness-improvement), [full workflow](docs/WORKFLOW.md), [Git management](docs/GIT_KNOWLEDGE_STORE.md) |
| Practical examples | [Voice and autonomous development](#voice-guided-and-autonomous-development-use-cases), [everyday tasks](docs/EVERYDAY_WORKFLOWS.md) |
| Cost and usage | [Save usage](#save-usage-and-improve-your-software-recursively), [measured comparison](docs/USAGE_BENCHMARK.md) |
| Problems and security | [Unrequested restrictions](docs/LIMITATIONS.md), [honest product evaluation](#an-honest-view-of-dots), [troubleshooting](docs/TROUBLESHOOTING.md), [Daybreak](docs/DAYBREAK_TRUSTED_ACCESS.md) |
| Writing and instructions | [AI prose](docs/AI_PROSE_USER_ADVOCACY.md), [project instruction packs](docs/PROJECT_INSTRUCTION_PACKS.md), [copyable prompts](docs/PROMPTS.md) |
| All guide pages | [Full categorized index](docs/LLM_WIKI.md), [mind map](docs/MIND_MAP.md), [machine readable tags and catalog](catalog.json) |

## Website or desktop app?

**Install the ChatGPT desktop app if you want the AI to use apps on your computer, edit files on it, write programs or test and repair software on that computer.** The website alone cannot control your computer's screen.

The website is great for asking questions, talking to your Dot, connected apps and cloud work. A Dot has its own cloud computer. It can also work on a different computer you have connected through the desktop app. Codex can write and test code in the cloud without using your PC.

| What you want to do | Where to start |
| --- | --- |
| Ask a question, draft a message or plan something | ChatGPT website or app |
| Give an ongoing job, check a list or set reminders | Your Dot on the website or app |
| Let the AI click buttons or use programs on your PC | ChatGPT desktop app with Computer Use enabled |
| Edit documents, create an app or fix a program on your PC | ChatGPT desktop app, select Codex and This computer |
| Write code without leaving your computer on | Codex Cloud or your Dot's cloud computer |
| Give instructions from your phone while your PC works | ChatGPT mobile app and your previously connected computer |

Download the [official desktop app](https://chatgpt.com/download/). Sign in to the same account. Open your Dot's profile, find Computers and allow access on the computer you want it to use. In desktop Settings, open Computer use and follow the available Any App setup. The [beginner quick start](docs/BEGINNER_QUICK_START.md) shows exactly what to do and includes simple projects you can try.

**New to AI?** Start with a document, a small file organizer, an email reply program or a Discord to email relay. You do not need to be a programmer. The [beginner guide](docs/BEGINNER_QUICK_START.md) includes prompts, examples and expected results.

## Make your AI and software better through repeated tests (Recursive Harness Improvement)

Improve the instructions and tools around an AI model by checking what works and what fails. This is called recursive harness improvement. Our [Automation Bot Program case study](docs/AUTOMATION_BOT_CASE_STUDY.md) shows real test results from a smaller local AI model, fixes to the tools around it and a new test that passed all eight questions. The case explains how to improve Qwen without changing the model weights or promising a fixed saving.

## Voice guided and autonomous development use cases

* [Voice guided app refinement](docs/VOICE_GUIDED_APP_REFINEMENT.md): talk through a running app, turn feedback into a reproducible job, verify the exact correction and retest with the owner.
* [Autonomous app refinement](docs/AUTONOMOUS_APP_REFINEMENT.md): the same positive goal with deterministic fixtures, a single writer and independent source and browser evidence.
* [YouTube playback acceptance battery](docs/YOUTUBE_ACCEPTANCE_BATTERY.md): proposed read and playback controls, safe synthetic tests and actual effect readback.
* [Email composition field placement repair](docs/EMAIL_COMPOSITION_FIELD_REPAIR.md): exact account, recipient, subject and body, with safe draft acceptance.

Each case separates product and model choice, published plan and usage prices, actual measurements, and current limitations.

## Save usage and improve your software recursively

**The core method:** Give your Dot the goal. Let it test the running app, then ask Codex to read the code. The Dot sends the findings to Astra to write and review the fix in GitHub. Codex installs the reviewed change. The Dot tests the app again and keeps going until the original problem is fixed.

> [Start here: the detailed setup and recursive improvement workflow](docs/WORKFLOW.md)

This walkthrough covers a brand new account, connecting GitHub, using Computer Use, giving agents programming tasks, installing changes, saving the job list, testing the final app and checking usage.

| Stage | Use |
| --- | --- |
| Coordinate, research and verify | Direct Dot work where supported |
| Develop and independently review | Astra or another eligible source worker |
| Build and install on the intended computer | Codex or a qualified local model or deterministic installer |
| Test actual behavior, retain failure evidence and repeat | The Dot with supported computer use |

Direct Dot work does not currently reduce the shared ChatGPT and Codex allowance. Separate ChatGPT or Codex tasks initiated by the Dot do count. Local models and other services have their own resources and costs. Track the actual route and compare equivalent completed work rather than assuming every swarm is free. This is why the method can conserve shared usage and reduce rework; the amount must be measured rather than promised. [Actual paired usage and recursive improvement benchmark](docs/USAGE_BENCHMARK.md) records correct outputs, visible meter changes, elapsed times and limitations. [Official usage terms](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits).

## Manual approvals or autonomous work?

You can start by reviewing everything, then let the Dot handle routine work independently within a clear task you authorize. Some app, account or system actions still need your approval. [Manual approval and autonomous work](docs/AUTONOMY_AND_APPROVALS.md) explains the settings, common interruptions, possible mistakes and how to make a routine reliable without giving it unlimited access.

## Audit unrequested additions and material limits

**Every material addition outside the accepted specification needs a visible record, even when a model intended to improve the product.** Ask the developer to identify the actual governing source, why the behavior was introduced, what it changes for the user and development, and whether the owner approved it. Use conspicuous text and a red badge where supported. Keep mandatory security and privacy controls; use supported alternatives. Remove avoidable restrictions through a reviewed correction, test the actual result, and never hide new behavior behind generic release notes.

[Human and model antifeature audit playbook](docs/LIMITATIONS.md#scope-and-provenance-audit) · [Machine readable examples and source evidence](docs/limitation_register.example.json)

## An honest view of Dots

Dots is useful, but in owner reported use context loss, uneven coordination and mechanical replies sometimes get in the way. A saved job list, reminders and checking the actual result can make the experience more dependable. Read the [honest product evaluation](docs/Product_Evaluation.md) for what works, what needs improvement, and which permissions and usage limits matter.

![Reliable assistant orchestration](docs/Orchestration.svg)

## Find your starting point

| I want to… | Read |
| --- | --- |
| I am new to AI or want to build a simple program | [Beginner quick start](docs/BEGINNER_QUICK_START.md) |
| Set up my Dot and give it a first task | [Getting started](docs/GETTING_STARTED.md) and [offline setup companion](docs/SETUP_RELEASE.md) |
| Make reminders, handle email drafts or prepare for meetings | [Everyday workflows](docs/EVERYDAY_WORKFLOWS.md) |
| Connect apps or a computer, sign in safely | [Computers and permissions](docs/COMPUTERS_AND_PERMISSIONS.md) |
| Check the separate Dots Access companion publication state | [Dots Access compatibility](docs/DOTS_ACCESS.md) |
| Use a Dot, GitHub, swarms, Codex or a local model to ship tested software | [Detailed workflow and recursive improvement](docs/WORKFLOW.md), [developer playbook](docs/DEVELOPER_PLAYBOOK.md) |
| Correct an unrequested restriction or disclose a material boundary | [Limitations and antifeatures](docs/LIMITATIONS.md) |
| Fix a paused task, missing file or approval issue | [Troubleshooting](docs/TROUBLESHOOTING.md) |
| Understand costs and usage | [Cost and usage](docs/COST_MINIMIZATION.md) |

## A useful working rhythm

1. State the result you want, the boundaries and what counts as done.
2. Give access only to the sources and tools needed for that job.
3. Review material decisions and confirm sensitive actions through the supported interface.
4. Check the actual result. A draft, accepted request or test pass is a stage, not always the final outcome.
5. Correct the specific missed step and retain the evidence. Stop when the goal is satisfied.

## Daybreak for authorized security work

Read the [Daybreak Trusted Access guide](docs/DAYBREAK_TRUSTED_ACCESS.md) for individual and organization eligibility, secure physical key setup, supported model tiers and a bounded defensive code review workflow. A Dot coordinates the work; it does not inherit program access automatically.

## AI prose and user advocacy

[Writing rules and user advocacy](docs/AI_PROSE_USER_ADVOCACY.md) cover positive accurate wording, plain language inspired by Simplified Technical English, and checking the finished documents and app screens.

## Reference library

* [Copyable prompts](docs/PROMPTS.md), [request continuity](docs/REQUEST_CONTINUITY.md), [context continuity](docs/CONTEXT_CONTINUITY.md) and [verified private profile](docs/VERIFIED_PROFILE.md)
* [Delivery workflow](docs/WORKFLOW.md), [job board](docs/JOB_BOARD.md), [reliability](docs/RELIABILITY.md) and [measurement](docs/MEASUREMENT.md)
* [Scheduling](docs/SCHEDULING.md), [external reminder walkthrough and plugin skeleton](docs/EXTERNAL_REMINDERS.md) and [project calendar](docs/PROJECT_CALENDAR.md)
* [Security policy](SECURITY.md) and [source register](docs/SOURCES.md)
* [Knowledge wiki](docs/LLM_WIKI.md), [mind map](docs/MIND_MAP.md), [topic catalog](catalog.json)

## Usage in plain language

Under the current published terms, work carried out by a Dot itself does not consume the shared ChatGPT and Codex allowance. Separate tasks it starts in ChatGPT Work or Codex do. Dot limits, subscriptions and separate service charges still apply. Check the [current OpenAI guidance](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) and your own Usage settings. The cost guide includes dated prices and a reproducible comparison worksheet.

## Standalone example software

The [local schedule manager](apps/local_schedule_manager/README.md) is a separate community example for local schedule records and draft handoffs. It does not establish a hosted Dot integration. Read the [Windows fixture acceptance](apps/local_schedule_manager/WINDOWS_ACCEPTANCE.md) before relying on it.

Last reference check: January 1, 2027 UTC. Product availability changes by plan, region, workspace and rollout. This handbook contains fictional examples and no account data. It is not an official OpenAI product or an installer. [MIT license](LICENSE).

* [Git management and knowledge store](docs/GIT_KNOWLEDGE_STORE.md), [cloud browser and local desktop automation](docs/CLOUD_BROWSER_LOCAL_AUTOMATION.md)

**[Project instruction packs and agent scaffolding](docs/PROJECT_INSTRUCTION_PACKS.md):** version, scope and retire reusable instructions without accumulating stale operating notes in application code.
