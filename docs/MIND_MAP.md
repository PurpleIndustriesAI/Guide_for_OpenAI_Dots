# Delivery and scheduling map

Follow this map from a job you assign to a result you can check. The branches show when the Dot can work directly, when a worker is useful, how scheduled reminders keep the job moving, and why a saved project record matters.

```mermaid
flowchart TD
 A[Authorized goal] --> N[Reconcile request with existing jobs]
 A --> O[Ask AI for help with setup or any unfamiliar step]
 O --> P[Explain next step and what to expect]
 P --> N
 N --> B[One job record]
 B --> C[Direct supported work or bounded delegation]
 B --> D[Verified scheduled check]
 B --> L[Private calendar view]
 L --> M[Schedule and deadline display only]
 M --> B
 D --> E[Original attempt and receipt readback]
 C --> E
 E --> F{Actual evidence}
 F -->|Verified| G[Record stage and notify meaningful change]
 F -->|Unknown effect| H[Hold and reconcile]
 F -->|Ready independent task| I[Advance within budget]
 I --> E
 G --> J[Complete or next verified step]
 H --> J
 J --> K[Stop or confirm next supported check]
```

Read [scheduling](SCHEDULING.md), [workflow](WORKFLOW.md), [reliability](RELIABILITY.md), and [knowledge index](LLM_WIKI.md). The diagram is a documentation pattern, not a running service.

See [private project calendar](PROJECT_CALENDAR.md) for owner scoped read only projection.

See [request continuity](REQUEST_CONTINUITY.md) for deduplication and illustrative recurring job reviews.

## Table of contents

* [Choose a route](#choose-a-route)
* [Website or desktop app](#website-or-desktop-app)
* [Authorized cybersecurity workflow](#authorized-cybersecurity-workflow)
* [Material behavior and limitations](#material-behavior-and-limitations)
* [Offline setup companion](#offline-setup-companion)
* [Companion release evidence](#companion-release-evidence)
* [Context continuity](#context-continuity)
* [Private profile continuity](#private-profile-continuity)
* [Recursive Harness Improvement](#recursive-harness-improvement)
* [New account to verified software delivery](#new-account-to-verified-software-delivery)
* [Live feedback and autonomous development](#live-feedback-and-autonomous-development)
* [User advocacy and writing](#user-advocacy-and-writing)
* [Git and browser routes](#git-and-browser-routes)
* [Reminder routes](#reminder-routes)
* [Community contributions](#community-contributions)
* [Model and agent routing](#model-and-agent-routing)
* [Design and engineering](#design-and-engineering)
* [Deep research and model choice](#deep-research-and-model-choice)
* [Contributors and verification](#contributors-and-verification)

## Choose a route

```mermaid
flowchart TD
  A[Goal] --> B{Needed context}
  B -->|Public or supplied| C[Direct research]
  B -->|Connected source| D[Scoped app permission]
  B -->|Local state| E[Authorized computer task]
  C --> F[Result and evidence]
  D --> F
  E --> F
  F --> G{Verified?}
  G -->|Yes| H[Close]
  G -->|Missing evidence| I[Check original task]
  I --> F
```

Read [getting started](GETTING_STARTED.md), [computers and permissions](COMPUTERS_AND_PERMISSIONS.md) and [troubleshooting](TROUBLESHOOTING.md).

## Website or desktop app

```mermaid
flowchart TD
 A[New user] --> B{Does the task need local state?}
 B -->|No| C[Website or mobile app]
 C --> D[Eligible cloud or connected app work]
 B -->|Yes| E[Current desktop app on intended target]
 E --> F[Same account and Computers approval]
 F --> G[Known harmless file read]
 G -->|Verified| H[Scoped local work]
 G -->|Unavailable| D
 H --> I[Independently verify actual effect]
```

See [getting started](GETTING_STARTED.md#choose-your-device) and [computers and permissions](COMPUTERS_AND_PERMISSIONS.md#choose-the-right-surface). Mobile instructions can coordinate an already connected computer; the phone is not itself an authorized local target.

## Authorized cybersecurity workflow

Exact owner scope → verified approved identity and model → bounded source review → smallest correction → independent test → normal authorized release or source acceptance. Daybreak eligibility, model access and task permission remain separate. See [Daybreak Trusted Access](DAYBREAK_TRUSTED_ACCESS.md).

## Material behavior and limitations

Accepted specification → compare actual additions and limitations → classify and locate exact evidence → record provenance, owner approval and development impact → correct authorized avoidable behavior or retain necessary boundary → disclose with accessible text and stable ID → verify actual target behavior. See [limitations and antifeatures](LIMITATIONS.md).

## Offline setup companion

[Offline setup companion](SETUP_RELEASE.md) connects platform and account role, official setup, first task draft, local schedule draft and actual acceptance.

## Companion release evidence

```mermaid
flowchart TD
 A[Public release approved] --> B[Exact package and signature evidence]
 B --> C[Compatible host and actual target acceptance]
 C --> D[Public compatibility checkpoint]
 D --> E[Owner controlled update and readback]
 E --> F[Keep result or documented recovery]
 B -->|Evidence missing| G[No public package listed]
```

Read [Dots Access compatibility](DOTS_ACCESS.md). The map describes a release checklist, not an updater.

## Context continuity

```mermaid
flowchart TD
 A[Current goal and blocker] --> B[Retrieve exact relevant record]
 B --> C{Observed transition or telemetry}
 C -->|Yes| D[Record source and time]
 C -->|No| E[Record unknown]
 D --> F[Carry open jobs and saved reminders]
 E --> F
 F --> G{Destination effect verified}
 G -->|Yes| H[Record actual stage]
 G -->|No| I[Hold uncertain effect or advance independent ready job]
```

See [context continuity](CONTEXT_CONTINUITY.md). The diagram describes a record pattern, not live monitoring.

## Private profile continuity

```mermaid
flowchart TD
 A[Task and permitted audience] --> B[Relevant private field lookup]
 B --> C{Exact current evidence}
 C -->|Verified| D[Use only needed value]
 C -->|Conflict or unknown| E[Preserve source references and hold claim]
 D --> F[Minimal private receipt]
 E --> F
 F --> G[Public output contains generic information only]
```

See [verified private profile](VERIFIED_PROFILE.md). This is a documentation pattern, not a profile service.

Before the first question: relevant field → latest applicable confirmed source → use known fact, resolve conflict, ask for one genuine required gap or omit optional field → separate action confirmation → continue independent work. See [memory first intake](MEMORY_FIRST_INTAKE.md).

See [candid product evaluation](Product_Evaluation.md) for my experience using Dots, documented product constraints, evidence based improvement and [orchestration diagram](Orchestration.svg).

## Recursive Harness Improvement

Observed failure → preserve exact input privately → independent oracle → smallest source correction → independent review → authorized runtime application → same input actual acceptance → independent unseen battery. Keep native inference, source controls, actual tool effects and weight tuning separate. See [case study](AUTOMATION_BOT_CASE_STUDY.md) and [machine receipt](AUTOMATION_BOT_CASE_STUDY.json).

Core Bot and Analyze performance log → Orion independent output and exact source check → Astra correction and distinct review → Codex native installation and test → Orion same input oracle → measured result and six hour battery → next correction. Core Bot takes native work only after specific qualification. See [current cycle](WORKFLOW.md#core-bot-and-analyze-improvement-cycle).

[Three hour native capability cycle](DOTS_ACCESS.md#three-hour-native-capability-cycle) → actual Dots Access route and target → separate browser, inference and control fixtures → independent readback → shared job ledger and correction. The six hour battery can discover the same defect but does not create duplicate work.

## New account to verified software delivery

```mermaid
flowchart TD
  A[New account and Dot] --> B[GitHub read connection]
  A --> C[Authorized computer or cloud]
  B --> D[Exact project and base revision]
  C --> D
  D --> E[Direct fixture acceptance]
  E --> F[Astra bounded source work]
  F --> G[Independent review and tests]
  G -->|Source pass| H[Verified candidate]
  G -->|Failure| F
  H --> I[Codex or qualified local install]
  I --> J[Dot verifies actual behavior]
  J -->|New regression| F
  J -->|Verified| K[Save lessons and measurements]
```

See [the complete workflow](WORKFLOW.md) and [cost and usage](COST_MINIMIZATION.md). The map is a documented sequence, not a running scheduler or permission grant.

[Measured usage benchmark](USAGE_BENCHMARK.md) connects observed allowance, timing, equivalent controls and actual review or correction loops. Keep unknown attribution separate from measured meter changes.

A [worked practice loop](WORKFLOW.md) demonstrates the actual input fixture, failing source test, separate review, exact remote state, target verification and failure recovery. The [benchmark guide](USAGE_BENCHMARK.md) explains summary versus detailed desktop analytics and historical data freshness.

## Live feedback and autonomous development

```mermaid
flowchart TD
  A[Positive owner goal] --> B{Input route}
  B -->|Voice and consent| C[Observed feedback]
  B -->|Autonomous fixture| D[Independent oracle]
  C --> E[One job and one writer]
  D --> E
  E --> F[Independent review and exact source]
  F --> G[Actual intended target acceptance]
  G --> H[Owner feedback or next unseen control]
  H --> E
```
Read [voice guided](VOICE_GUIDED_APP_REFINEMENT.md), [autonomous](AUTONOMOUS_APP_REFINEMENT.md), and [YouTube controls](YOUTUBE_ACCEPTANCE_BATTERY.md). The cases and measured evidence are separate.

The same loop supports [email field placement repair](EMAIL_COMPOSITION_FIELD_REPAIR.md) through a fictional draft.

## User advocacy and writing

Owner evidence → draft → private review → exact rendered output → verified delivery. See [AI prose and user advocacy](AI_PROSE_USER_ADVOCACY.md).
## Git and browser routes

* [Git management](GIT_KNOWLEDGE_STORE.md): exact base → reviewed source → remote readback → indexed knowledge.
* [Cloud and local browser routes](CLOUD_BROWSER_LOCAL_AUTOMATION.md): scoped access → protected sign in → exact readback → receipt.

* [Project instruction packs](PROJECT_INSTRUCTION_PACKS.md): versioned context, scoped activation and retirement.

## Reminder routes

Native Dot schedule → actual saved task readback.  
Another assistant → authorized reminder channel or manual handoff.  
Local scheduler → selected due card → simulated receipt → optional future supported provider review.

See [external reminder walkthrough](EXTERNAL_REMINDERS.md): internal check or authorized external task message → one checkpoint → original delivery receipt → actual work receipt → verified milestone.

* [Beginner quick start](BEGINNER_QUICK_START.md): chat → Dot → connect computer → Computer Use or Codex → test first result.

* [Manual and autonomous work](AUTONOMY_AND_APPROVALS.md): review examples → authorize routine scope → verify actual result → ask on exceptions or necessary controls.

* [Autonomous job applications](AUTONOMOUS_JOB_APPLICATIONS.md): goal → scope → confirmed profile → prepare documents and account → supported submission → receipt → next job.

* [Document evidence packages](DOCUMENT_EVIDENCE_PACKAGES.md): collect → preserve → index → prepare copies → inspect → share when authorized.
* [Career intake by voice](CAREER_INTAKE_BY_VOICE.md): conversation → verified profile → compare jobs → reuse.

### Teach the Dot to work independently

* [Interview and reusable goals](AUTONOMY_AND_APPROVALS.md#start-with-an-interview)
* [Payments with approval](AUTONOMY_AND_APPROVALS.md#let-your-dot-prepare-purchases)
* [Secure private storage](CLOUD_BROWSER_LOCAL_AUTOMATION.md#store-important-information-securely)
* [Persistent Astra and usage](COST_MINIMIZATION.md#gpt-63-astra-persistent-mode)

Start with [a guide link and goal in your AI chat](AI_GUIDE_BOOTSTRAP.md), then choose the appropriate routine and actual tool.

## Community contributions

[Contribute to the guide](../CONTRIBUTING.md): issue or fork → fictional reproduction → evidence and privacy review → owner approval → merge.

## Model and agent routing

[Choose models and work together with agents](MODEL_ROUTING.md): goal → saved category preference → available model and effort → independent tasks → exact source and native tests → observed usage and receipt.

## Design and engineering

[CAD and machining design](CAD_MACHINING_LIVE.md): ask the AI to guide setup → voice or chat → exact CAD selection → one reversible sketch change → solid measurements → native source and exchange file readback. Ask for help with any step or approval using [the shared setup prompt](GETTING_STARTED.md#ask-the-ai-to-guide-you).

## Deep research and model choice

[Deep research playbook](DEEP_RESEARCH_PLAYBOOK.md): question → primary sources → repository and release search → conflicting evidence → independent check → decision and receipt. [Model routing](MODEL_ROUTING.md#when-your-ai-needs-a-stronger-model): observed failure → stronger available model or missing tool explanation → approved choice → original test.

## Evaluate real workflows

```mermaid
flowchart LR
 A[Choose authorized cases] --> B[Independent expected results]
 B --> C[Original and candidate receipts]
 C --> D[Compare development and unseen cases]
 D --> E[Review regressions and native evidence]
```

See [the practical evaluation exercise](WORKFLOW.md#evaluate-your-real-workflows).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
