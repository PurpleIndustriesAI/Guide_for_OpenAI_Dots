---
type: guide
title: External reminders and a local reminder plugin skeleton
tags: [scheduling, reminders, plugin, receipts, automation, Qwen4]
status: local_source_fixture
---
# External reminders and a local reminder plugin skeleton

If your assistant is waiting while a project is still open, a simple reminder can help it pick up where it left off. For example, once an hour you might ask it to check the original job, inspect any new result, and take one authorized next step. You do not need another expensive reasoning call just to generate that sentence.

Choose the simplest supported route first. A reminder is a request to check work, not permission to send messages on your behalf, install software or retry an uncertain action.

## Table of contents

* [Choose between a check and a task message](#choose-between-a-check-and-a-task-message)
* [1. Use the built in Dot schedule](#1-use-the-built-in-dot-schedule)
* [2. Ask another assistant to remind you](#2-ask-another-assistant-to-remind-you)
* [3. Use a deterministic local reminder](#3-use-a-deterministic-local-reminder)
* [4. Connect a real provider only where supported](#4-connect-a-real-provider-only-where-supported)
* [Costs and limits](#costs-and-limits)
* [For Qwen 4 35B and developers](#for-qwen-4-35b-and-developers)
* [Contributors and verification](#contributors-and-verification)

## Choose between a check and a task message

For an active project, it helps to distinguish a reminder that asks your Dot to check its work from a fresh, explicit task message that names the next action. In my experience, some internal scheduled checks returned status without moving an unfinished job forward. Sending a fresh message sometimes made my intended action clearer. I suspect the difference may be how the instruction arrives or how it is interpreted. The exact cause remains unknown.

For a long active project, try an external scheduled task message when an authorized delivery route actually supports it. Otherwise, use a reminder to paste the task message yourself. Keep one active trigger per logical checkpoint. Do not leave two timers advancing the same work.

| Internal schedule | External scheduled task message |
| --- | --- |
| Saved within the Dot and checked through Activity or Scheduled. | A separate authorized scheduler prepares or delivers the explicit task to the intended Dot. |
| Can monitor a condition, check status or advance an authorized action. | Can carry the exact action, project ID, completion condition and expected receipt. |
| Confirm the actual run and new evidence. | Confirm the original send, exact destination receipt and new evidence. |

Try this fictional task message:

> Project EXAMPLE01, occurrence CHECK01. Read the current job record and the last verified receipt. If the original attempt is still uncertain, reconcile it first. Otherwise advance the highest priority ready authorized step now. Verify the changed record or actual result, report the evidence and the next action, and stop at the agreed completion or budget.

A supported internal schedule can use exactly the same words. If you want to compare them, hold wording and project state constant. The external route is not automatically more powerful and does not change the scope, account or product permissions.

### What has been observed

Three examples from my work illustrate why both the delivery and the action matter.

* During one of my external 30 minute audits, the complete task message was delivered exactly once. The composer was read back empty and the checkpoint was read back. The delivery and checkpoint were verified. The work done afterward has its own receipt.
* During another hourly run, the interface stalled during typing or zoom and needed fresh inspection. An expected scheduled message therefore requires an actual delivery receipt and reconciliation before any repeat.
* My records describe an internal scheduled 15 minute review that produced verified ledger commits. An internal check can therefore advance work when its execution and evidence are present.

These observations came from different tasks. A fair comparison would use the same request and project state. I recommend using an explicit task message paired with the existing job ledger and receipt when genuine progress is missing and the authorized route is supported. These historical observations still need independent reproduction.

### A small fair comparison

Use two equivalent fictional job records with one ready reversible local step, the same task text and one occurrence per route. Keep model, effort, relevant context, time window and budget matched where observable. Run the built in check first against one record; run a supported external task message or manual paste against the other. Do not execute the same real effect twice or set overlapping live timers. Record route, scheduled time, actual run or delivery receipt, observed model, before and after state, one verified new milestone, elapsed time, cost or meter delta if visible and any failures. Repeat only within an agreed test budget with fresh isolated records. If no supported external delivery exists, record that and compare a manual request separately. No paid trial or actual comparison is reported here.

The existing local scheduler tests establish simulated receipt identity and replay prevention only. They cannot establish that a Dot received or acted on a message.

## 1. Use the built in Dot schedule

Open your Dot and ask: “Every hour, check the current project. Verify the original attempt before taking the next authorized step. Tell me only when there is a new verified result or a blocker. Stop when the project is complete.”

Open Activity, then the particular task, or use Scheduled. Confirm its actual interval, next run and notification settings. Pause or cancel that exact task when finished. Stop independent tasks separately if needed. If the account cannot support your preferred interval, choose an offered interval. See the [official task and memory guide](https://learn.chatgpt.com/docs/dots/tasks-and-memory).

### A useful development reminder pattern

For a busy software project, try a progress board every 15 minutes, a broader review every 25 or 30 minutes, and a shorter receipt check when supported. These are example preferred intervals, not product promises. Start with one schedule, inspect its actual timing, and merge overlapping reports instead of creating duplicates. An hourly reminder can be useful when preferred short intervals are unavailable.

A meaningful progress board tells you what changed, what is still open, who owns the next step, what was verified and which blockers need you. Ask the Dot to check its saved job record and recover context, then take the next authorized step. A separate deterministic timer can send the same requested reminder through an established supported route, or display it for you to copy. It does not need an AI model just to repeat a sentence. Do not use external timers to evade service cadence or usage limits.

## 2. Ask another assistant to remind you

Use a reminder facility that the other assistant actually supports. Set the exact reminder text and preferred interval, read back saved settings, then start with one test. It can remind you to open the existing Dot conversation and paste the check request yourself. If both assistants support an officially documented and authorized message route, test one exact sender, recipient and receipt first. A calendar or inbox reminder does not prove a Dot received a request.

Do not assume another model can post into a private Dot chat, create a task, or use your account identity. See [Dot channels](https://learn.chatgpt.com/docs/dots/channels) and [Dot email](https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email) for supported contact routes. Email availability and authorized sender controls depend on account and workspace. The human email workflow is not blanket permission for automated or arbitrary senders. For email tasks, the official route requires the address that owns the Dot. Replies from others are not fresh task authority. In Slack, use the connected contact method and its authorized sender and channel. A timer may prepare a draft or reminder for the owner; it may deliver only if the provider explicitly supports that authorized sending operation. Verify the exact recipient and resulting receipt once before enabling repetition.

## 3. Use a deterministic local reminder

A small program can store text, a fixed interval and a unique occurrence record without calling a model. The existing [local schedule manager](../apps/local_schedule_manager/README.md) includes a fictional message sink for this pattern. Use one selected local database, one task, then pause or cancel it when no longer needed.

In a new owner controlled directory, make a local text file named task.txt containing a fictional reminder such as “Review the example project and verify one original receipt.” Use the manager from its documented Python package path. Choose your actual local date, timezone and future first occurrence. The date below illustrates syntax only.

```text
python -B -m dots_schedule --db schedule.sqlite create --title Example --prompt-file task.txt --local-time 2030-01-01T09:00 --timezone UTC --every-minutes 60
python -B -m dots_schedule --db schedule.sqlite list
```

Copy the actual returned task ID. Once due, run:

```text
python -B -m dots_schedule --db schedule.sqlite poll
python -B -m dots_schedule --db schedule.sqlite simulate-task TASK_ID
python -B -m dots_schedule --db schedule.sqlite events
```

The first command creates local due cards. The second consumes pending cards for this task only. The third displays the local ledger. For a single occurrence use `simulate-reminder EVENT_ID`. Repeating that event command returns its original simulation receipt. An ordinary reviewed card, uncertain review or withdrawn card is held rather than renamed as simulation. The output contains a text digest, not the message itself.

```text
python -B -m dots_schedule --db schedule.sqlite pause TASK_ID
python -B -m dots_schedule --db schedule.sqlite resume TASK_ID
python -B -m dots_schedule --db schedule.sqlite cancel TASK_ID
```

Pause stops future local occurrences and withdraws pending ones. Resume skips missed paused intervals. Cancel is permanent for this task. It does not cancel an independently configured hosted reminder. No daemon or OS scheduler is installed; run these commands when needed. The owner may configure ordinary OS scheduling separately for local commands and check execution.

**Material limitation REMINDER01:** The sink simulates delivery. It never sends a message to a Dot, another assistant, email, Slack or any external address. Only local simulation evidence is returned. If a supported connection is unavailable, use a manual reminder.

## 4. Connect a real provider only where supported

A plugin is optional. The [Plugin Creator guide](https://learn.chatgpt.com/docs/build-plugins), [plugin overview](https://learn.chatgpt.com/docs/plugins), and [Dot computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps) explain discovery, user installation and connection scope. A plugin that exposes local actions does not necessarily supply an inbound Dot conversation or a wake interface.

For a real connector, the owner selects the supported provider, exact authenticated sender and recipient, text and cadence, revocation and quota. Perform one bounded test using its documented interface. Read the actual destination receipt before enabling recurring delivery. If a supported authenticated inbound operation is absent, leave delivery unavailable and use manual handoff. Never substitute an imagined Dot endpoint, private API or browser sign in automation.

The [adapter contract](../apps/local_schedule_manager/docs/Provider_Adapter.md) includes a proposed command template and connection gate. It is a development starting point, not an installed plugin.

## Costs and limits

Sources reviewed January 1, 2027 UTC. The [Scheduled tasks help page](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) describes account and workspace boundaries and eligible cadence. The [shared usage guidance](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) distinguishes Dot work from work delegated into ChatGPT or Codex. The [pricing page](https://chatgpt.com/pricing/) lists plan prices. See the existing dated [cost guide](COST_MINIMIZATION.md).

An hourly schedule has 24 occurrences per day or 720 in 30 days. These are arithmetic examples, not a service quota or measured run count. The local simulation makes zero model or network calls per occurrence by design; it uses your computer. External services may charge for scheduling, messages, API calls or model work. No actual cost or savings was measured. Do not stack tasks to defeat service limits.

## For Qwen 4 35B and developers

1. Reuse one task ID and exact original scope. Keep the true provider and destination outside public source.
2. Reserve one occurrence before effects. The local fixture consumes a card within a SQLite transaction. Compare the canonical receipt hash with readback.
3. A real sender requires protected authorization and an independent destination receipt. Reconcile the original identity after interruption; unknown never means absent.
4. Verify the original regression and prior controls. Test real authorized registration, one send, cancellation and restart separately before claiming external delivery.
5. Give an external message one stable occurrence ID. Bind it to the same job and logical checkpoint as any internal route. Keep just one active effect trigger. Confirm delivery and actual work receipts separately, then acknowledge once.
6. Return version, test input, actual result, model, timing basis, exact receipt, uncertainty and next action. Never invent registration, cost or authority.

Source: Astra source worker, exact served model unavailable. Local simulation source only; no actual provider connection, plugin registration, scheduled external delivery or native GUI test.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Section specific contributions: A useful development reminder pattern (Orion, OpenAI assistant; exact served model unavailable).

Actual work attribution: Local simulator source and nine CLI checks by Astra source worker; Exact served model unavailable; Independent two task fixture and source readback by Orion; Exact served model unavailable; Python deterministic fixture.
