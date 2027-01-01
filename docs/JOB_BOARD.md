---
type: guide
title: Job board and ledger
id: GUIDE05
category: Operations
tags: [job_board, ledger]
status: documentation
---
# Job board and ledger

A job board is your checklist for everything the AI is doing. It answers three questions: what is finished, what is still being worked on, and what needs your attention? Each job gets one permanent record so that repeated reminders and multiple workers do not create copies of the same task.

Use a stable record for every intended effect. Keep attempts and notifications separate.

| Field | Purpose |
| --- | --- |
| Job ID, category, tags | Stable identity and searchable grouping |
| Owner and approved scope | Accountability and boundaries |
| Base and candidate revision | Reproducible source |
| Status and attempt ID | Current stage and deduplication |
| Evidence and acceptance | What is actually verified |
| Last check and last progress | Distinguish polls from results |
| Next action, blocker and owner | Actionable next decision |
| Actual model, route and budget | Record observed model and shared or separate usage, or unknown |
| Stage timestamps | Separate accepted, started, tested, reviewed, published, installed and verified times |
| Rollback reference | Restore previously accepted behavior |

## Table of contents

* [Sample job board](#sample-job-board)
* [Contributors and verification](#contributors-and-verification)

## Sample job board

Fictional sample; all IDs, counts and receipts are invented for illustration.

**Job board · 7:15 PM**

New verified releases: 0. Three jobs advanced.

| Job | Category and tags | Status | Evidence | Next |
| --- | --- | --- | --- | --- |
| DEMO01 | Coding, regression | Reviewed | 12 fictional source checks passed | Verify candidate behavior |
| DEMO02 | Documentation, accessibility | Published | Fictional revision receipt R02 | Inspect navigation |
| DEMO03 | Integration, security | Held | Approval not recorded | Obtain exact approval |
| DEMO04 | Research, costs | Ready | No evidence yet | Direct Dot research |

No completion is claimed from these source or publication stages. The coordinator advances independent ready work and holds only the unavailable dependency.

See [prompts](PROMPTS.md) and [measurement](MEASUREMENT.md).

For recurring reviews and notification deduplication, see [Scheduling](SCHEDULING.md). The [Core Bot and Analyze improvement cycle](WORKFLOW.md#core-bot-and-analyze-improvement-cycle) uses this same ledger for six hour regression batches and immediate corrective work. Keep actual schedule receipts and operational identifiers in the authorized private workspace; the public sample is fictional.

For long requests or multiple deliverables, use [request continuity](REQUEST_CONTINUITY.md) to distinguish new work, refinements and duplicates, preserve attempt ownership and reconcile stage receipts during active work.

For an observed context transition or an ordinary review, see [context continuity](CONTEXT_CONTINUITY.md) for measured telemetry, unknown states, carry forward and blocker first retrieval. Never count a context refresh as a job outcome.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
