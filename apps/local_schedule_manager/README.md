# Local scheduled task manager

A simple local reminder helps you return to a project without asking a model to repeat the same instruction. Each hour, for example, create a local card to review the example project. Inspect the cards, simulate local delivery, and pause or cancel the task. See the [human walkthrough](../../docs/EXTERNAL_REMINDERS.md).

Version A3 source prototype. Category: scheduling, local task custody, portability, privacy. Source author: Astra, OpenAI assistant; exact served model identifier unavailable. The Python implementation runs locally, with an optional Tk desktop window and a standard library command line. This is a standalone local application, not an OpenAI product or a connected schedule service.

## What this app does

Write your own task and choose an explicit local date/time and IANA timezone. A task can happen once, or repeat after a fixed interval of UTC minutes. The app turns due occurrences into durable local review cards. The desktop view polls every 30 seconds while open; the command line can poll on demand. This generates no remote message, model request or notification. Closing the window stops local polling. Restart preserves the schedule and pending cards; backlog polling is bounded to 128 cards per call and never silently drops overdue active occurrences.

Choose pause or cancel to stop future local occurrence generation. Pausing or canceling withdraws unreviewed cards; review already in progress is held uncertain. Resume starts only from a future occurrence, not from a missed paused interval. A paused one-time task that elapsed expires rather than silently replaying. Local acknowledgement creates a single immutable receipt hash; it proves only that the local review was acknowledged, not that the described task was executed anywhere.

The interface displays external scheduled task execution as unavailable. It can prepare a human-readable draft from your authored task and proposed UTC recurrence. Review and submit that draft yourself using the official Scheduled interface if available. Local polling and hosted schedules are separate; pause one if you do not need both.

## Quick start

Python 3.11 or later with SQLite 3.35 or later and IANA timezone data. For the GUI also install the platform's supported Tk library if it is absent. For Windows, Python's IANA timezone database may need the normal `tzdata` dependency. Nothing is downloaded automatically. Choose a private, owner-only directory locally and a new file name for this database. On Windows use an owner controlled folder with appropriate ACLs; the prototype does not independently verify native ACLs. POSIX owner-only directory and file mode checks are implemented.

```text
python -B -m dots_schedule --db schedule.sqlite gui
python -B -m dots_schedule --db schedule.sqlite list
python -B -m dots_schedule --db schedule.sqlite provider
```

Run these from the chosen private local workspace with the package available on Python's module path. The GUI lets you create a schedule, poll due local cards, pause/resume/cancel, acknowledge locally, and view a provider draft. No automatic clipboard copy or external submission.

For command line use, put the local authored task in a UTF8 file selected by you:

```text
python -B -m dots_schedule --db schedule.sqlite create --title Example --prompt-file task.txt --local-time 2030-01-01T09:00 --timezone UTC --every-minutes 60
python -B -m dots_schedule --db schedule.sqlite poll
python -B -m dots_schedule --db schedule.sqlite events
python -B -m dots_schedule --db schedule.sqlite prepare-provider-plan TASK_ID
```

The illustrative date is fictional, not a proposed real schedule. Omit the interval for a one-time schedule. Use the actual generated task ID. `show-local-plan` is an explicit local display of the authored task text. Do not capture that output into a public log. `list` deliberately excludes the authored prompt; titles and schedule metadata may still be private. Use `review EVENT_ID` to acknowledge a local card, and `recover EVENT_ID ATTEMPT` to hold an interrupted local review after checking it.

## Time and state

The first wall-time occurrence is resolved using IANA timezone data; extreme wall times outside supported UTC bounds give a typed validation error. Valid UTC boundary seconds are preserved. with nonexistent DST times rejected and ambiguous times requiring explicit fold 0 or 1. An interval is fixed UTC elapsed time, not recurring local clock time; it may shift local wall time when DST changes. A local-clock recurrence is not implemented in this version. Provider availability and cadence are independent from these local settings.

Events use a deterministic digest of the local task ID plus UTC occurrence. Generation and advancement share one SQLite transaction. Two instances competing for a due event create one record. A valid local acknowledgement claim has one current attempt; a mismatch, duplicate, interrupted or revoked claim cannot be converted to a new positive receipt. An unrelated preexisting SQLite database is rejected without modification, and the application schema has an explicit ID and version.

## Official scheduling and limitations

See [Scheduled tasks in ChatGPT](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) and [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), reviewed 2026-12-30. Official scheduling availability, timing, limits and usage allowances depend on the account/plan/workspace. The local app does not extend these limits, spoof user messages, emulate the app's private routes, submit via browser automation, or use device control as permission to register tasks. No hidden external analytics or network clients are included. A future compatible connector must use supported, current, authenticated scheduling operations; see [Provider adapter contract](docs/Provider_Adapter.md).

## Verify

```text
python -B -m unittest discover -s tests -v
```

Cloud proof for this revision: 26/26 fictional unit tests, including the 17 retained tests, and nine actual local CLI subprocess checks. No network or external delivery. The prior revision recorded eight CLI checks. The test cases cover UTC and DST, concurrent reservation, crash uncertainty, rollback on failed event insert, exact identity, pause/cancel, local private metadata boundary, unrelated database preservation and unavailable provider. The Tk window requires native rendering/visual acceptance; no such acceptance, hosted schedule delivery or third party account access is claimed by this source review. No release or installation.

[Source index](docs/INDEX.md) | [Provider adapter](docs/Provider_Adapter.md) | [Qwen guide](docs/QWEN.md) | [Wiki](docs/WIKI.md) | [Mind map](docs/MIND_MAP.md)

## Simulate a reminder locally

Use actual IDs from create and poll. These commands consume only pending local cards for the chosen task or occurrence. Repeating that event command returns its original simulated receipt. Pause or cancel withdraws pending cards.

```text
python -B -m dots_schedule --db schedule.sqlite poll
python -B -m dots_schedule --db schedule.sqlite simulate-task TASK_ID
python -B -m dots_schedule --db schedule.sqlite simulate-reminder EVENT_ID
```

**Material limitation REMINDER01:** No external messages are sent. The local receipt records simulation only. The reviewed_local state is shared by ordinary review and simulation; the distinct digest identifies simulation and the explicit command verifies it. No schema migration is required. Use the CLI because the optional desktop GUI does not expose these new commands. See the [adapter contract](docs/Provider_Adapter.md).
