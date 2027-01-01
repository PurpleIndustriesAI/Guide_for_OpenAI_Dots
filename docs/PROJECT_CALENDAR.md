---
type: guide
title: Private project calendar view
tags: [calendar, agenda, owner, privacy, receipts, deduplication]
status: documentation
---
# Private project calendar view

When many projects are underway, a separate calendar can show what is due, what is waiting and what the AI already finished. You can use it to plan your day without confusing a development deadline with an appointment or a reminder that fires automatically.

Design and source review only; no live calendar service integration is established here.

A project calendar is a read only view of approved private work records, not a separate execution engine. Provide month and agenda views, an explicit refresh, the calendar timezone, and a separate owner action and worker action. Record the target device only when verified. Clearly identify dates that are scheduled, deadlines that are due, and overdue work that has no verified completion. Leave unavailable timestamps blank rather than guessing. A date only deadline expires after that local date; explicit instants need an offset or time zone. Never infer event duration.

Assign one stable local event identity per intended item. Reuse the same identity for the calendar projection of that item. Deduplicate equal projections; hold contradictions for review. A source test, publication, installation and verified outcome need separate observed timestamps. A calendar item or reminder does not establish a completed effect or authorize a worker to act.

Keep the private catalog and calendar file in protected owner storage. Require the existing owner session and same origin read boundary. Read only the intended catalog, with bounded input, no external calls or writes by default. Do not publish real calendar records, event titles, device identities, private paths, source links, credentials or case information. A public guide should use invented sample values only. Confirm actual permission and scope again before any future external calendar operation. Use the existing supported scheduling controls for actual reminders rather than creating duplicate recurring tasks.

Qwen 4 35B: validate known schema and exact event identity. Reject malformed dates and contradictory duplicates. Preserve owner and worker responsibilities, stage receipts and privacy scope. Report missing data or unsupported integration precisely. Verify the read only UI at narrow and wide viewports, including an unavailable or unauthorized catalog; check that stale confidential content is cleared. Do not post, dispatch, or activate a calendar task.

## Table of contents

* [What worked in practice](#what-worked-in-practice)
* [Contributors and verification](#contributors-and-verification)

## What worked in practice

A historical Windows refresh exercise recorded 283 unique project jobs, with 18 pending. The same three views were refreshed on two computers and each destination was read back independently. This demonstrates that a single private task record can support matching views across devices. Bot acknowledgment was not established and the historical exercise was not rerun for this guide. No personal records or device identities are included.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Writing credit: Astra style source contributor, exact served model unavailable. See [the section attribution record](SECTION_ATTRIBUTION.json).
