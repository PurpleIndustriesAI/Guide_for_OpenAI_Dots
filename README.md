# Guide for OpenAI Dots

A practical, independent handbook for giving a personal AI assistant useful work, following it through, and checking the result.

Start with one real task. You do not need a swarm, a special prompt or a complicated setup.

> Check my connected calendar tomorrow morning. Tell me what changed, flag any conflicts and give me the links to the events. Do not edit anything.

Review the saved task and the first result. Once it works, add another responsibility.

## An honest view of Dots

Dots is useful, but in owner reported use context loss, uneven coordination and mechanical replies sometimes get in the way. A durable job record, careful scheduling and independent acceptance can make the experience more dependable. Read the [candid product evaluation](docs/Product_Evaluation.md) for what works, what needs improvement, and the real permission and usage boundaries.

![Reliable assistant orchestration](docs/Orchestration.svg)

## Find your starting point

| I want to… | Read |
| --- | --- |
| Set up my Dot and give it a first task | [Getting started](docs/GETTING_STARTED.md) and [offline setup companion](docs/SETUP_RELEASE.md) |
| Make reminders, handle email drafts or prepare for meetings | [Everyday workflows](docs/EVERYDAY_WORKFLOWS.md) |
| Connect apps or a computer, sign in safely | [Computers and permissions](docs/COMPUTERS_AND_PERMISSIONS.md) |
| Check the separate Dots Access companion publication state | [Dots Access compatibility](docs/DOTS_ACCESS.md) |
| Delegate software work without losing track of it | [Developer playbook](docs/DEVELOPER_PLAYBOOK.md) |
| Correct an unrequested restriction or disclose a material boundary | [Limitations and antifeatures](docs/LIMITATIONS.md) |
| Fix a paused task, missing file or approval issue | [Troubleshooting](docs/TROUBLESHOOTING.md) |
| Understand costs and usage | [Cost and usage](docs/COST_MINIMIZATION.md) |

## A useful working rhythm

1. State the result you want, the boundaries and what counts as done.
2. Give access only to the sources and tools needed for that job.
3. Review material decisions and confirm sensitive actions through the supported interface.
4. Check the actual result. A draft, accepted request or test pass is a stage, not always the final outcome.
5. Correct the specific missed step and retain the evidence. Stop when the goal is satisfied.

## Reference library

* [Copyable prompts](docs/PROMPTS.md), [request continuity](docs/REQUEST_CONTINUITY.md), [context continuity](docs/CONTEXT_CONTINUITY.md) and [verified private profile](docs/VERIFIED_PROFILE.md)
* [Delivery workflow](docs/WORKFLOW.md), [job board](docs/JOB_BOARD.md), [reliability](docs/RELIABILITY.md) and [measurement](docs/MEASUREMENT.md)
* [Scheduling](docs/SCHEDULING.md) and [project calendar](docs/PROJECT_CALENDAR.md)
* [Security policy](SECURITY.md) and [source register](docs/SOURCES.md)
* [Knowledge wiki](docs/LLM_WIKI.md), [mind map](docs/MIND_MAP.md), [topic catalog](catalog.json)

## Usage in plain language

Under the current published terms, work carried out by a Dot itself does not consume the shared ChatGPT and Codex allowance. Separate tasks it starts in ChatGPT Work or Codex do. Dot limits, subscriptions and separate service charges still apply. Check the [current OpenAI guidance](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) and your own Usage settings. The cost guide includes dated prices and a reproducible comparison worksheet.

## Standalone example software

The [local schedule manager](apps/local_schedule_manager/README.md) is a separate community example for local schedule records and draft handoffs. It does not establish a hosted Dot integration. Read the [Windows fixture acceptance](apps/local_schedule_manager/WINDOWS_ACCEPTANCE.md) before relying on it.

Last reference check: December 31, 2026. Product availability changes by plan, region, workspace and rollout. This handbook contains fictional examples and no account data. It is not an official OpenAI product or an installer. [MIT license](LICENSE).
