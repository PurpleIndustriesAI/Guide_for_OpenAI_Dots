---
type: guide
title: Context continuity and blocker first reporting
tags: [context, compaction, job_board, receipts, blockers, memory, Qwen4]
status: documentation
---
# Context continuity and blocker first reporting

Have you ever returned to a long AI conversation and found that it forgot a decision you made? This page explains how to keep a project moving even when the conversation changes. A saved job record lets you and the Dot recover the last result, open problem and next step without starting again.

The guide shows how to recover your work and what you can do when exact context measurements are unavailable.

## Table of contents

* [What compaction feels like](#what-compaction-feels-like)
* [Instructions for AI agents](#instructions-for-ai-agents)
* [Make context changes observable without inventing them](#make-context-changes-observable-without-inventing-them)
* [Blocker first retrieval](#blocker-first-retrieval)
* [Copyable board template](#copyable-board-template)
* [Qwen 4 35B implementation guidance](#qwen-4-35b-implementation-guidance)
* [Contributors and verification](#contributors-and-verification)

## What compaction feels like

Your assistant may suddenly forget a decision you made earlier, even if the conversation still looks the same to you. Compaction reduces the amount of earlier content available to the model. A saved checkpoint preserves the goal, latest decisions and exact evidence so the assistant can pick up where it left off. A coding chat in Codex can be compacted with the supported `/compact` command; a Classic ChatGPT conversation can reach a length limit and need a fresh chat. Dots can recover relevant context from saved records. Read the [product comparison](Product_Evaluation.md#context-and-usage) for details.

## Instructions for AI agents

## Make context changes observable without inventing them

A long working conversation may be summarized, shortened, restarted or refreshed. Only report a compaction or other context transition as observed when a supported interface provides that event or the user explicitly confirms it. Record its actual observed time with timezone, event source and uncertainty; if no event or time is available, say **transition not observed** or **time unknown**. Do not infer an event from a different response style, a long conversation, a message count, a stalled worker or a new job board.

Context capacity is not the same as account usage, message allowance, saved memory, a model's advertised maximum window or the amount a particular turn can use. Record a context percentage only when the actual relevant session exposes current measured telemetry. Include its observation time, source, scope and whether it was before or after the transition. An old measurement is historical, not current. If telemetry is absent, show **context remaining: unknown**. Do not calculate it from a generic model specification, total conversation size or apparent message count.

An estimate of remaining messages is separate from any measured capacity. Show it only if supported remaining token telemetry is available together with a documented sample of observed per turn token consumption for the same route; supply method, sample size, measurement time and uncertainty. For example, divide measured remaining tokens by the measured representative tokens per message, round down, and record both inputs. Never include an unsupported token value. Label it an estimate, not a quota or a guarantee. A supported provider estimate can also be reported with its source and stated limits. If either prerequisite is absent, show **estimated messages remaining: unknown**. Do not convert a context percentage by itself into a message count.

## Blocker first retrieval

Check relevant saved facts and the original authorized source before the first question, not only after a task stalls. See [memory first intake](MEMORY_FIRST_INTAKE.md) for the decision checklist and fictional regression cases.

1. Start with the current goal, exact acceptance criteria, approved scope, the newest owner decisions and one stable record per intended effect.
2. Read the blocker and current job stage before searching. Retrieve only the authorized previous decision, exact source revision, original attempt receipt or destination readback needed to settle it. Prefer durable records to a remembered summary; label stale and unverified material. Never treat a memory entry as a new permission or a worker report as proof of effect.
3. When records conflict, keep both references, identify the most recent applicable owner decision and reconcile actual destination state. Do not silently replace, discard or recreate missing evidence. Hold uncertain external effects until original receipt or destination readback is known.
4. Carry forward open jobs, dependencies, exact accepted revision, next accountable action and previously saved reminders. Reuse stable IDs, preserve original schedules and do not create a replacement reminder merely because context changed. Verify the next occurrence and status through the supported interface when accessible. If not accessible, record unknown rather than duplicate it.
5. Advance an independent authorized ready job when another is blocked. Report meaningful changes rather than artificial activity. Retain the minimum private state needed for continuity; do not copy unrelated personal information, credentials, raw prompts, internal instructions or private records into a public guide.

## Copyable board template

Use this template when an observed transition or a normal requested review warrants a board. A board can also report unknown context telemetry without asserting a transition. Do not schedule extra notices just to publish this template.

| Field | Record |
| --- | --- |
| Board time | Actual review timestamp and timezone |
| Context transition | Event type, observed timestamp and source, or unknown |
| Context remaining | Measured percentage, sample time and scope, or unknown |
| Estimated messages remaining | Supported estimate plus method, sample size and limits, or unknown |
| Carry forward | Open job IDs, newest decisions and relevant receipt references |
| Existing reminders | Stable reminder IDs, verified next occurrence or unknown, no duplicate |
| Current jobs | Stable ID, actual stage, last verified evidence, next action, accountable owner and blocker |
| Meaningful change | Actual stage transition with independent receipt; separate check time from progress time |

Separate a source review, publication, installation and final target acceptance. Keep known failure and negative test results beside the relevant stage. A test pass is not permission to send, install or mark an actual outcome complete. A worker acceptance or reminder acknowledgment is not evidence of completion. Do not copy a fictional board or an earlier telemetry value into a live report as current.

Example: [machine readable fictional board](context_board.example.json). Its values demonstrate unknown handling and stage custody; they do not describe a real account, device, context window, person or job. The tests validate this example contract only, not a running product.

## Qwen 4 35B implementation guidance

Use a small persisted board record, strict typed fields, stable IDs and a deterministic comparison to the previous board. First read the exact blocker record; then select one supported lookup. Store the resulting evidence reference and observed time before changing status. Preserve the original reminder ID and schedule. Use null for unavailable telemetry rather than a fabricated zero. A source test can validate the board format, but must not manufacture an event, receipt or permission. After an uncertain effect, obtain readback before any repeat. Test duplicate IDs, stale telemetry, unobserved transitions, unsupported estimates, missing evidence and false completion. Use the normal authorized interface; no separate monitoring service is installed by this guide.

See [job boards](JOB_BOARD.md), [request continuity](REQUEST_CONTINUITY.md), [reliable handoffs](RELIABILITY.md), [measurement](MEASUREMENT.md) and [scheduling](SCHEDULING.md).

For private profile facts, follow [verified private profile](VERIFIED_PROFILE.md) rather than copying the profile into a context handoff.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
