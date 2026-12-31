# Dots cost minimization guide

**Let Dots handle work directly whenever supported. Reserve the shared ChatGPT and Codex allowance for tasks that genuinely require it.**

A practical, independent guide to coordinating Dots, Astra, GitHub, Codex and deterministic tools from a single request. The goal is lower cost per verified outcome, not more messages or more agents.

## Current usage status (December 28, 2026)

OpenAI states that work performed directly by a Dot currently does not reduce the shared ChatGPT and Codex allowance. If a Dot initiates a ChatGPT or Codex task, that task consumes the shared allowance. This distinction also applies when comparing direct Dot computer use with a delegated coding task; confirm which surface actually performs the work. Direct Dot work is not a guarantee of unlimited access, zero subscription cost, or free third party services.

[Official shared usage guidance](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) | [Dot availability and limits](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)

## Start here

| Topic | Guide |
| --- | --- |
| Pricing, usage and Skydive | [Cost and usage](docs/COST_MINIMIZATION.md) |
| Single request delivery loop, GitHub and review | [Workflow](docs/WORKFLOW.md) |
| Reliability, acceptance and rollback | [Verification](docs/RELIABILITY.md) |
| Saved Dot instructions and copyable prompts | [Prompts](docs/PROMPTS.md) |
| Long requests and continuity | [Request continuity](docs/REQUEST_CONTINUITY.md) |
| Organized job board and generic sample | [Job board](docs/JOB_BOARD.md) |
| Scheduled checks, receipts and productive follow through | [Scheduling](docs/SCHEDULING.md) |
| Linked reference notes and workflow map | [Knowledge wiki](docs/LLM_WIKI.md) · [Mind map](docs/MIND_MAP.md) |
| Equal scope cost comparison | [Measurement](docs/MEASUREMENT.md) |
| Security and privacy | [Security policy](SECURITY.md) |
| Machine readable topic catalog | [Catalog](catalog.json) |

## Quick start

1. Give your Dot one objective with a clear scope, permissions, acceptance tests and budget.
2. Use direct Dot work for planning, research, supported connector actions, verification and any supported computer use it performs itself.
3. Delegate independent source investigations, patches and review only when necessary. Treat a model name or swarm as a staffing choice, not a billing classification.
4. Pin the GitHub revision. Assign one writer per overlapping change. Require independent review and regression tests.
5. Use deterministic validation and reserve ChatGPT or Codex tasks for capability gaps. Confirm the meter before delegating.
6. Reconcile the actual result with the job record. Iterate bounded corrections until the accepted outcome is verified, or report a precise blocker. Continue unrelated authorized work rather than repeatedly polling.
7. For recurring work, verify the actual saved schedule and inspect the original task receipt. Request useful progress notifications rather than frequent unchanged status messages. The [scheduling guide](docs/SCHEDULING.md) explains what can be measured and when to stop.

## Subscription reference

| Plan | Published monthly price (USD) | Shared allowance windows |
| --- | ---: | --- |
| Plus | $20 | Five hours and weekly where shared usage has rolled out |
| Pro 100 | $100 | Weekly |
| Pro 200 | $200 | Weekly |
| Pro 500 | $500 | Weekly |
| Business Standard | $25 per seat ($20 annual equivalent) | Five hours and weekly |
| Business Premium | $125 per seat ($100 annual equivalent) | Weekly |

Direct Dot tasks currently do not draw down the shared allowance; eligibility and separate Dot limits apply. Do not upgrade solely for coordination that an eligible Dot can already perform. Compare actual delegated usage, required capabilities and approved costs.

Sources: [Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus), [Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers), [Business](https://help.openai.com/en/articles/8792828-chatgpt-business-overview).

All examples are fictional. No account usage, credentials, personal records or machine details are included. This documentation is not an agent installer or an affiliated OpenAI or GitHub product. [MIT license](LICENSE).

## Standalone local schedule manager

[Run the reviewed local schedule manager source](apps/local_schedule_manager/README.md). It manages local schedules and draft handoffs, not external execution. See [Windows fixture acceptance](apps/local_schedule_manager/WINDOWS_ACCEPTANCE.md).
