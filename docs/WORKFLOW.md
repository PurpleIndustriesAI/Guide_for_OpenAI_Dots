---
type: guide
title: The Dot developer workflow and recursive improvement
tags: [onboarding, github, plugins, computer_use, astra, swarm, codex, local_model, testing, installation, savings, receipts, recursive_improvement, desktop_app, website, mobile, device_acceptance, core_bot, analyze, six_hour_battery, regression_oracle]
status: documentation
---
# The Dot developer workflow and recursive improvement

This guide shows how to get started with a new account and finish a real software project. Your Dot manages the job and checks the result. Other AI workers help write and review the code. A worker with access to your computer installs the change. GitHub saves the code and its history. The Dot keeps testing until the app works.

## Table of contents

* [The improvement loop in plain language](#the-improvement-loop-in-plain-language)
* [Recursive Harness Improvement in practice](#recursive-harness-improvement-in-practice)
* [Evaluate your real workflows](#evaluate-your-real-workflows)
* [1. Start with a new account](#1-start-with-a-new-account)
* [2. Test computer use before depending on it](#2-test-computer-use-before-depending-on-it)
* [3. The savings and routing strategy](#3-the-savings-and-routing-strategy)
* [4. Build the first real software job](#4-build-the-first-real-software-job)
* [Scope and antifeature review before integration](#scope-and-antifeature-review-before-integration)
* [5. The recursive improvement loop](#5-the-recursive-improvement-loop)
* [Core Bot and Analyze improvement cycle](#core-bot-and-analyze-improvement-cycle)
* [6. Instructions for the Dot and smaller models](#6-instructions-for-the-dot-and-smaller-models)
* [7. Keep the system organized and working over time](#7-keep-the-system-organized-and-working-over-time)
* [8. First day checklist](#8-first-day-checklist)
* [9. Detailed operator playbook](#9-detailed-operator-playbook)
* [10. Record actual desktop usage analytics](#10-record-actual-desktop-usage-analytics)
* [App refinement paths](#app-refinement-paths)
* [Contributors and verification](#contributors-and-verification)

## The improvement loop in plain language

You describe the goal and the Dot opens the running app with Computer Use. The Dot runs a test battery and records exactly what failed. Codex examines the relevant local code and returns source findings to the Dot. The Dot sends the problem and evidence to the Astra swarm, which researches, writes and independently reviews a GitHub patch. The Dot checks the returned revision and hands the reviewed installation to Codex. After Codex installs it and returns an actual receipt, the Dot opens the app again and runs the same battery. If the failure persists or a new regression appears, the Dot repeats the loop using the new evidence. You can give feedback or stop the process at any stage. During live tests, speak or type to the Dot while you look at the app. Discover new needs together, update the goal and expected tests, then send the new evidence through the same improvement loop. See [voice guided app refinement](VOICE_GUIDED_APP_REFINEMENT.md).

[See the illustrated sequence](Orchestration.svg). Use a qualified local worker in place of Codex only when its actual capability is established. Save each verified stage in the job record; resume from the last known state after a reminder, not from the beginning.

This is an independent operating method using supported product capabilities. It is not an OpenAI product, a special billing arrangement or a way to bypass access checks.

## Recursive Harness Improvement in practice

Read the [actual Automation Bot Program case study](AUTOMATION_BOT_CASE_STUDY.md) for anonymous local Qwen results, tool failure recovery, independent source controls and explicit instruction scaling. Improve the external instructions, validators, tools and receipts before considering model training. A fresh reasoning result passed eight of eight independently checked cases; the earlier tasks used different inputs. Keep actual runtime acceptance separate from source tests.

For an existing authorized Dots Access installation, the separate [three hour native capability cycle](DOTS_ACCESS.md#three-hour-native-capability-cycle) checks browser, inference and computer control with the same ledger.

## Evaluate your real workflows

Test one change at a time: a skill, system prompt, model setting, tool or MCP connector. Choose a few past tasks that you are allowed to reuse. Remove secrets and personal details. Keep the original prompt, expected result and actual evidence in a private record. Do not collect private sessions automatically.

1. Decide what success looks like before running either version. Ask a separate reviewer to check the expected answer and the exact permitted tool effects.
2. Reserve some examples as unseen tests. Do not use those examples while changing the instructions.
3. Run the original and candidate under the same conditions. Record the actual model, tool versions, elapsed time, error and observed tool effects. Record tokens only when measured. Use test copies or simulated writes, and never repeat an uncertain live action.
4. Compare correctness and effects first, then time and usage. Repeat comparable fresh runs when results vary. If a new version fixes one task but breaks another, keep the regression open.
5. Ask the Dot to explain the change in plain language and save the evidence with the job. Keep the independent acceptance test separate from the code author.

Try the small offline example from the repository root:

```bash
python examples/session_eval.py examples/session_eval_fixture.json
```

This compares four fictional receipt pairs. It reports development and held out results separately, shows incorrect tool effect counts and preserves missing token measurements as unknown. It does not run an agent, read chat history, measure live usage or certify actual tool effects. Supply only independently checked, sanitized receipts. A count is a teaching example; real effects also need destination, action, identity and receipt evidence.

For Qwen 4 35B: make the case list, ask a distinct reviewer to set the expected output and effect, collect comparable receipts, run the evaluator, inspect any regression, and record the exact source and model revision. Do not convert an unknown result into a pass. Use native acceptance through the normal route only after source review.

Inspired by [Kun Chen's public post](https://www.threads.com/@kunchenguid/post/DhquXahGRdD), part one of three. The other two parts were not verified. See the official [OpenAI skill evaluation guide](https://developers.openai.com/blog/eval-skills) and [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices).

## 1. Start with a new account

### Choose a surface first

For a new account, the website can start Dot setup and support chat or eligible cloud tasks. The current ChatGPT desktop app is the practical starting point for the full local engineering workflow because the normal Dot computer connection is established there. Install it on each supported target you intend to connect. The coordinator can subsequently receive instructions from the website or mobile app while work runs through the authorized route. Do not infer local access from a website conversation.

| Need | Starting route | Acceptance |
| --- | --- | --- |
| Read public sources or connected app data | Dot on website or app | Verify the actual source |
| Prepare isolated source code or portable tests | Dot cloud computer or eligible coding environment | Exact source and test receipt |
| Access local files, terminal, native application or hardware | Current desktop app and approved target computer task | Harmless read first, then actual intended local effect |
| Review results remotely | Android or iOS ChatGPT app | Same account and intended task receipt |

See [device setup](GETTING_STARTED.md#choose-your-device), [computer and permission choices](COMPUTERS_AND_PERMISSIONS.md#choose-the-right-surface) and [official desktop transition](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app). On desktop, Chat, Work and Codex are separate task surfaces. Prepared Codex Cloud tasks can be started or continued on eligible supported devices; do not assume the full desktop Codex selector is offered on web or mobile.

### Set up the human side

1. Create or sign in to your own ChatGPT account. Open [Dots](https://chatgpt.com/dots) and follow the setup prompts if the feature is offered. Choose a name and check the intended workspace. Availability depends on account eligibility, region, workspace and rollout. See [official setup](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot).
2. Install the official ChatGPT desktop app on a computer you intend to connect. Obtain it from [the official download page](https://chatgpt.com/download), not a repackaged installer. Sign in to the same eligible account. Desktop web is useful when local applications are not required; the installed app and explicit computer connection are necessary for the documented Dot local device route.
3. Open the Dot profile on the computer. Under Computers, select the current computer and review the access confirmation. Allow the requested access only if you intend the Dot to work there. Keep the app running and the computer online while it works. Repeat for any distinct computer you want to use. [Official computer setup](https://learn.chatgpt.com/docs/dots/computers-and-apps).
4. Make a small disposable test folder. Ask the Dot to identify the current computer and show a file listing from that folder. The cloud computer and your own computer have separate files and sessions. Do not assume the same name, application, or file exists in both places.
5. Open Settings, then Usage. Record the visible allowance period and remaining amount before trying any delegated work. Also review credit and automatic reload settings. This prevents a surprise when additional tasks count against a shared allowance.

The normal Dots setup does not need a third party extension, local model or custom plugin. Add those only after the basic workflow works.

### Install and configure GitHub

GitHub is the collaboration service, Git is the local version control program, and GitHub CLI is an optional command line program for the service. They are related but not interchangeable.

1. Create your own GitHub account at [github.com](https://github.com/). Secure it with the account's normal authentication options. Create a small **private** practice repository with a README using the GitHub website. Give collaborators only the permissions they actually need.
2. In ChatGPT, open Settings, then Plugins. Find GitHub or the plugin containing its supported GitHub connection. Open its installation and account connection screen. Authorize the ChatGPT app on GitHub and select the practice repository. Do not approve access to every private repository just to complete this exercise. An organization owner may have to approve the connection.
3. Return to the same ChatGPT account and ask the Dot to read the exact repository README and report its branch and revision if supported. Compare with the visible GitHub page. New repositories generally take about five minutes to appear; confirm the correct account, organization, repository selection and approvals before reconnecting. The standard connection retrieves source as needed rather than maintaining a synchronized index. A public web search result alone does not establish that the GitHub plugin can read a private repository.
4. The standard ChatGPT GitHub app provides repository reads, not commits or pushes. Test write capability separately through an authorized coding route such as Codex or GitHub CLI if you intend the Dot to edit source. Ask the chosen worker for a fictional change on a review branch rather than main, then verify the actual diff in GitHub. An additional write capable connector must independently establish its allowed operations. Do not mistake a connection or a proposed diff for repository write permission.
5. For local development install Git from [Git's official downloads](https://git-scm.com/downloads) and GitHub CLI from [the official CLI instructions](https://cli.github.com/). Install the appropriate versions for your operating system. GitHub CLI is optional if the connected app can perform the required operations.

Run the following checks in your own approved terminal. If you already have the intended account signed in, do not replace its connection.

~~~sh
git --version
gh --version
gh auth status
~~~

If you have not connected GitHub CLI, this is the supported browser authentication command. Complete the sign in in the browser yourself and check the selected account and scope.

~~~sh
gh auth login --hostname github.com --web
~~~

Verify only the intended repository. Replace OWNER and REPO with your own fictional practice repository, not this guide's repository.

~~~sh
gh repo view OWNER/REPO --json nameWithOwner,isPrivate,defaultBranchRef
~~~

To obtain a local checkout, first select a suitable development folder in your own terminal. Never clone into a folder containing unrelated work. If you have an existing checkout, inspect and reuse it rather than making competing copies.

~~~sh
gh repo clone OWNER/REPO
git status
git rev-parse HEAD
~~~

Authentication is separate on every computer and cloud environment. A connected GitHub plugin does not automatically sign GitHub CLI in, and installing GitHub CLI does not automatically connect a ChatGPT plugin. Do not put tokens in chats, commands, logs, screenshots or repositories. See [GitHub connection in ChatGPT](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt), [GitHub CLI quickstart](https://docs.github.com/en/github-cli/github-cli/quickstart) and [GitHub CLI authentication](https://docs.github.com/en/github-cli/github-cli/authenticating-with-github-cli).

### Configure coding environments and optional companion tools

If your account supports Codex, select Codex in the desktop app for local development, or use an eligible Codex Cloud task route for isolated cloud coding. Follow [Using Codex Cloud](https://help.openai.com/en/articles/20001545-using-codex-cloud) to create, prepare, test and publish an environment on desktop or web. Select the authorized practice repository and only the dependencies required to run its documented tests. Then start a small task from the published environment. Each new task has isolated working files, and the person using it still needs their own repository permissions. Check the exact branch and remote write route separately. Keep secrets in the environment's supported protected secret mechanism rather than adding them to source. For native work, use the connected computer with the actual OS and required application.

If you use a separate local model or a community computer control component, first verify its origin, license, version, exact package, dependencies and supported registration method. The independent Dots Access companion, Agent Cursor, browser workspace and protected account adapters are distinct from OpenAI Dots. Consult [Dots Access compatibility](DOTS_ACCESS.md) for a verified public package if one becomes available. This guide does not provide private packages, account settings, credentials or an unrestricted control endpoint. If no verified companion is listed, start with the official computer setup above.

### Qwen 4 35B setup and acceptance prompt

A local Qwen model is optional and separate from the standard Dot account. Use an existing authorized runner, actual model identity and supported local device or cloud route. Do not install weights, register tools or grant permissions solely because this guide mentions them. First ask the model to perform this bounded check.

~~~text
Identify the exact target computer and available tools. Read only the
authorized disposable folder. Return its known file content or digest,
the actual route and the observed result. Confirm the intended source
revision. Do not install anything or change permissions. If only cloud
access is available, continue independent source checks and hold local
acceptance. Never retry an uncertain effect. Wait for a separate
authorized installation task after the fixture read passes.
~~~

Keep the verified receipt. A local worker qualifies for routine installation or computer use only after the intended effect has been independently observed through its supported route.

## 2. Test computer use before depending on it

The coordinator should personally perform direct supported acceptance when available. Ask which computer and route it actually uses before the first action. A separate ChatGPT or Codex task may perform a local operation, so classify it by the real execution route rather than the assistant's label.

Use a dedicated test window, local test page or disposable document with no sensitive information. Do not use login forms, payment sites, production systems or another person's data for training. If the computer is busy, use a safe separate surface or defer the conflicting input.

| Stage | Exercise | Independent check |
| --- | --- | --- |
| 1. Identity | Ask the Dot to identify the selected computer and current available tools | Confirm the named computer and that the actual read succeeded |
| 2. Read | Open or inspect a harmless local fixture | Match the displayed content to a known expected value |
| 3. Click | Click a named button in the fixture once | Independently read the resulting status or counter |
| 4. Type | Enter a unique fictional phrase into a disposable field | Read back the exact phrase before proceeding |
| 5. Scroll | Scroll a known test page | Confirm the displayed heading, not merely a reported input |
| 6. File | Create one disposable authorized text file | Read it back and compare expected content or hash |
| 7. Browser | Open an authorized fixture and verify a visible result | Compare page identity, field value and final state |
| 8. Recovery | Run a test designed to return an uncertain result | Stop new effects, inspect the destination, and record the failure without replay |

Ask the Dot to identify supported computer use, not to infer it from a status badge. A tool request, an accepted handoff, a screenshot from another environment, and an actual independently checked effect are different evidence. If a capability is missing, record it precisely and continue independent work. If supported access requires a user action, use the normal confirmation or sign in route. Do not alter access just to pass a test.

**Copy this acceptance prompt**

~~~text
Use direct supported computer use if available. Identify the actual computer,
target window and execution route. Work only in the disposable fixture I
authorize. Perform one harmless read, one click, one text entry and one
scroll. Read the actual result after each operation. Record the expected
result, observed result, evidence, elapsed time and failure if any.
If an effect is uncertain, inspect the destination before any retry.
Do not start a separate usage consuming task unless it is within my stated
budget. If an operation needs a different route, explain exactly why.
~~~

For repeatable testing, run five representative tasks over two sessions first. Repeat the same known answer exercise on each intended device. A local model can take over routine tasks only when it gives the same observable result, not because it sounds confident.

## 3. The savings and routing strategy

OpenAI currently excludes work the Dot performs itself from the shared ChatGPT and Codex allowance. Separate tasks the Dot starts in ChatGPT Work or Codex do count. The Dot can also have separate limits; other providers may charge separately. Consult [current shared usage](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) and your actual Usage screen. The saver is correctly routing work, not hiding where it runs.

Use the least expensive qualified execution route for each specific stage:

| Work | Preferred route | Evidence required |
| --- | --- | --- |
| Intake, planning, research and project records | Direct Dot work and connected app reads | Source, job record and actual retrieval |
| Routine deterministic commands, checks and hashes | Direct supported tools on the right computer or cloud | Exact results and independent readback |
| Parallel source research and code correction | Astra workers where offered and appropriate | Actual model and route, scoped source changes and test receipts |
| Independent source review | Separate eligible worker with original evidence | Exact candidate, independent tests, findings and verdict |
| Large code change or native build beyond qualified direct tools | Codex or equivalent supported coding task | Candidate revision, tests, actual usage classification |
| Longer complex goal with repeated iterations | GPT 6.3 Astra Persistent mode if available | Clear goal, actual tests, stop condition, observed shared allowance |
| Routine install or test on a controlled host | Qualified local model or deterministic installer | Package identity, installed state and observed target effect |
| Native acceptance and diagnosis | Dot directly where supported; otherwise authorized target task | Actual application result and independent oracle |

Astra names describe an available model choice, not a guarantee that a particular account can start a swarm or that every worker route has the same meter. Use the product's supported model and task selector when offered, and allow the coordinator to name the actual worker if a requested variant is unavailable. Never invent a model label, tool, remaining allowance or telemetry value.

A local model uses resources on its host. Measure setup cost, energy, hardware contention, time, errors and repair effort. Reserve expensive usage for work that demonstrably needs it. A simple deterministic program is often better than a model for a checksum, an exact comparison, a schema test or a receipt.

For a challenging goal involving several iterations, see [Persistent Astra setup and costs](COST_MINIMIZATION.md#gpt-63-astra-persistent-mode). Keep the same session for the same goal and use a separate worktree for genuinely independent edits.

### Measure an actual saving

Compare similar tasks under the same eligibility, model, starting allowance window and acceptance criteria.

* Record Usage before and after the task if available.
* Separate direct Dot work, separate ChatGPT or Codex work, external provider spend and local compute.
* Record time, verified completion, number of retries, failed steps, and whether human intervention was needed.
* Compare ordinary routing against the coordinator workflow using equivalent work. Report measured results only. If an allowance reading is missing, mark it unknown.
* Stop when the outcome is verified. Do not create tasks merely to keep agents busy.

Our first [actual paired benchmark](USAGE_BENCHMARK.md) returned correct results using the Dot and Codex, including seven independent coding checks. Classic ChatGPT also returned the exact structured result. A recursive Astra source correction improved a synthetic regression from two of seven to seven of seven passing checks. Across these small samples the shared rounded meter showed zero percentage points of visible change for each route. This is an observed meter result, not an exact per task saving. See the measured timing, failed model request, correction loop, caveats and public plan price comparison in the benchmark.

## 4. Build the first real software job

Start from a known working revision. Give the Dot the goal, repository, intended device, version, acceptance criteria, preserved functionality and desired release level. Let it find the existing job, current source and any prior results before creating another task.

### Phase A: Intake and scope

The Dot records a stable job ID and one accountable current owner. Define the problem in terms of what is actually wrong, with the expected result and original observation. Use a small reproducible input. Attach the original screenshot or failing output privately where necessary; public records should use synthetic examples instead.

Example: a fictional app shows a blank panel after closing its details sidebar. The desired behavior is an expanded content table, with the visibility control remaining available. Preserve sorting, selection, keyboard behavior and existing permissions.

### Phase B: Route to independent source workers

Ask the Dot to identify work that is genuinely independent. Split source investigation, alternative design, regression reproduction and independent review only when the scopes do not collide. A single writer owns an overlapping file or release branch. One operator owns a shared device input session. A second worker should not edit the same file merely to be productive.

Give Astra a concise work packet, not an entire conversation. Ask for an exact source change from the pinned parent, focused regression tests, retained passing tests, compatibility notes, rollback and model attribution. Separate genuine failures from dependency skips and unavailable tests.

**Copy this source dispatch**

~~~text
JOB DEMO001, attempt 1
Target: my authorized repository, exact base revision as verified by the Dot
Goal: reproduce and fix the scoped sidebar defect
Preserve: existing behavior, user settings, permissions, APIs and unrelated code
Acceptance: original failing case passes and relevant retained tests pass
Return: smallest diff, exact candidate revision or source artifact, SHA256 if
applicable, commands actually run, expected and observed results, failure
or skip counts, rollback, author model, elapsed time and remaining scope
Do not merge, deploy or modify unrelated files. Report when finished.
~~~

If the candidate comes as an archive rather than a commit, verify its digest and manifest, materialize it into a clean isolated workspace, apply the exact patch against the pinned base, and compare the expected changed files and rollback. A file hash is not a signature or authorization. The actual release process still applies.

### Phase C: Independent review and source verification

Choose a distinct eligible reviewer. Give it the original user requirements, exact parent and candidate, failing example and expected output. Do not feed it only the author's verdict.

Ask it to reproduce the failure against the parent, run the same input against the candidate, run relevant retained controls, check scope and security, and try a few material edge cases. Inspect the actual changed file, not a statement that it was updated. Read the exact remote candidate after publication.

If review finds a defect, return the smallest reproducible witness to the original source owner with expected and observed behavior. Keep successful tests in the next attempt. Reject a candidate that adds a material restriction not requested by the user, unless a necessary limitation is disclosed and a supported alternative is provided. The [limitations register](LIMITATIONS.md) explains how.

### Phase D: Prepare a verified release

When the source is independently ready, verify the exact branch and source revision, intended target OS and architecture, required dependencies, release artifact digest and signer where applicable. Keep the known accepted package and supported recovery procedure.

Use the ordinary authorized PR, merge, release and install process. A source checkpoint may be published to a review branch without promoting it to the default branch. Do not manufacture a test pass from a compilation exit code or a published PR.

Check that the install destination and user scope are the intended ones. Do not copy a private repository into a public release, or treat generated logs and profiles as releasable artifacts.

### Phase E: Have Codex or the qualified local model install and test

Use the actual intended system only for work that genuinely requires its local state, hardware, installed software or graphical interface. Prefer a qualified routine installer or local model when it has already demonstrated the capability. Use Codex for the exact native deliverable when simpler routes cannot do it reliably. Keep source corrections in the source lane.

**Copy this native installation dispatch**

~~~text
JOB DEMO001, attempt 2
Install the independently reviewed package on the exact computer I authorize.
Before installing, verify current application version, intended package,
digest, signer if applicable, required compatibility and rollback route.
Use the normal documented installer and only its required permissions.
Do not touch unrelated applications, personal files, settings or credentials.
After installation, report the actual installed and loaded version, process
state, and one bounded native smoke test. Return the exact evidence and
failure if any. Stop if the package or target identity differs.
Do not repeat an uncertain install or change until it is reconciled.
~~~

A separate delegated task is not an invisible continuation of direct Dot usage. Record its actual route and budget, and never rely on a model instruction as a billing cap.

### Phase F: The Dot does acceptance

After receiving the install receipt, the Dot should resume the work directly when the necessary capability is available. It verifies the exact installed identity and repeats the original regression at the real supported entry point. Inspect the actual application state, menu, shortcut, output file, response or other effect that mattered to the user. A UI screenshot may demonstrate a visible effect; a deterministic state read or independent output provides stronger evidence where available.

In the sample sidebar job, test the button, confirm the sidebar actually closes, confirm the table expands, verify the control remains accessible, reopen the sidebar and verify existing behavior. Record the test environment, elapsed time, version, observable result and any failure. Do not claim that another machine or version is fixed merely because the first one passes.

## Scope and antifeature review before integration

Compare the accepted specification with the proposed source diff before each independent review. Require a searchable record and visible disclosure for every material unrequested addition, even a useful convenience proposed by a model, and every material limitation. Identify exact project owned governing code, origin and approval, user impact, development impact, supported alternatives and test evidence. Use official public references for external restrictions, and unknown when the cause is not established. Preserve necessary protection and correct only authorized avoidable behavior. Do not integrate new material behavior until the owner has reviewed its scope. See the [complete human and model audit workflow](LIMITATIONS.md#scope-and-provenance-audit) and [example register](limitation_register.example.json).

## 5. The recursive improvement loop

A completed source test is not the end of a real application job. Each newly observed failure becomes a reproducible input, a narrow source correction, an independent review, a tested release and a fresh native acceptance run. Repeat only while there is a genuine, bounded next step.

~~~mermaid
flowchart TD
  A[Goal and original failing behavior] --> B[Dot plans and records job]
  B --> C[Astra source correction]
  C --> D[Independent review and tests]
  D -->|Failure| C
  D -->|Pass| E[Verified release candidate]
  E --> F[Codex or qualified local installation]
  F --> G[Dot actual target acceptance]
  G -->|Specific regression| C
  G -->|Unknown effect| H[Reconcile destination]
  H --> G
  G -->|Verified| I[Close job and save lesson]
  I --> J[Update reusable instructions and benchmark]
~~~

When a test fails, retain the evidence and the passing controls. Classify the failure as source, dependency, packaging, permission, runtime, target identity, delivery, test oracle or unknown result. Keep the stage and accountable owner explicit. Avoid replaying effects whose status is unknown. When the root finds the failure in an external or local prerequisite, continue independent work using other verified routes without hiding the limitation.

Once the corrected result passes, save the reusable lesson in the project as a regression fixture and short operating procedure. Test that a smaller model can reproduce the steps on a synthetic fixture before assigning it the real capability. Over time the procedure can replace expensive repeated reasoning with deterministic execution.

## Core Bot and Analyze improvement cycle

I recommend using this same engineering loop for routine automation bots and research or media analysis assistants. A performance log is a starting point. The goal is to improve the actual result, not just generate a new report about it.

When you or a bot log a failure, slow response or missed requirement, follow these steps:

1. Orion, the coordinating Dot, retrieves the original input, actual output and receipt. It independently checks the reported result through a supported route and reads the relevant GitHub source at the exact revision. Record what was reproduced and what remains unknown. Preserve real prompts and account details privately.
2. Orion creates or updates one stable job with an independent expected result. Astra investigates the smallest failing component and prepares a source correction with the original regression, retained controls, fresh cases and exact rollback. A distinct reviewer checks the exact candidate, security and actual tests.
3. Codex performs the necessary authorized installation and test on the intended host, using the reviewed revision and normal release route. Orion verifies the actual installed version and independently tests the original input through the same supported entry point. Use Core Bot for a native step instead only after its particular capability has been qualified on that target.
4. Compare the original and corrected output using the same independent oracle and timing boundary. Record actual durations by stage, failed assertions, error category, model and version if observed, input identity, source and package revision, effect receipt, and next action. Unknown timing or model identity stays unknown. If a failure remains, return the new witness to Astra and repeat. A source pass does not finish native acceptance.
5. Every six hours, when enabled within the agreed schedule and budget, run a batched regression battery across qualified Core Bot and Analyze tasks. Reconcile already active jobs first, then group independent ready failures and assign one writer per overlapping source and one actor per live destination. Run positive, negative and unseen controls, compare baseline and current results, and advance actionable corrections immediately. Do not wait six hours before addressing a fresh confirmed problem. Continue safe independent work if a dependency is unavailable. Stop or suspend the schedule when its authorized scope, budget or duration ends.

For Core Bot, the battery can cover a fictional source edit, deterministic tests, rollback, context recovery and read only computer use. Verify actual installed behavior and successive independent successes before transferring a routine Codex capability. For Analyze, compare coverage of the same source, independent corroboration, dates, exact unanswered evidence gaps, prose quality, actual response time and delivery. Use an isolated fixture or a verified draft destination for repeated tests so that an uncertain post, message or other consequential effect is never sent again. Before any repeat that could cause an effect, reconcile the previous attempt and independently verify the destination. Preserve unknown outcomes as unknown.

**Routing history:** January 1, 2027. The current recommendation supersedes any earlier temporary pause on new Codex tasks for this engineering loop. Its original start date is unavailable in this guide's source history. The prior constraint remains historical, not a current blanket routing rule. Codex remains the native install and test worker until Core Bot qualifies for the specific step. This is a workflow recommendation for supported, authorized and budgeted routes, not a change to permissions, account limits or unrelated jobs.

### Qwen 4 35B steps for each attempt

~~~text
1. Read the existing job and attempt record. Do not create a duplicate.
2. Match the original input identity, expected result and exact source.
3. Record the actual output, tool route, model and version, or unknown.
4. Run the assigned deterministic checks. Compare each with the oracle.
5. Report elapsed time for each measured stage and any exact failed check.
6. Return the result, error, source revision, evidence and rollback reference.
7. If a possible effect is unknown, stop effects and reconcile the receipt.
8. Wait for the coordinator to assign the next authorized stage. Never
   promote your own correction or treat source tests as native success.
~~~

Store the actual records in the authorized private job ledger. The [measurement guide](MEASUREMENT.md), [scheduling guide](SCHEDULING.md), [job board](JOB_BOARD.md) and [Automation Bot Program case](AUTOMATION_BOT_CASE_STUDY.md) explain the existing evidence and scheduling conventions. This section describes a proposed operating cadence; it does not start a schedule or claim that either bot has already passed the battery.

## 6. Instructions for the Dot and smaller models

Copy the following into the Dot's supported customization interface or a project instruction file that you own. These are collaboration preferences, not platform permissions. Adjust the schedule and budget for your account.

~~~text
You are the project coordinator. Follow the goal through observable completion.
Retrieve the existing project record and relevant prior decisions before
creating a job. Give each intended effect a stable ID and each attempt a
separate ID. Track repository, target, current stage, owner, evidence,
elapsed time, actual model, usage route, next action, and blocker.

Use direct supported research, computer use and deterministic tools for work
you can perform yourself. For independent source work, assign a bounded
Astra or other eligible worker where available and budgeted. Do not create
duplicate workers or overlapping writers. Name the actual model used.

For each source fix, keep the exact original regression and expected
behavior. Request the smallest patch, tests, exact source revision,
artifact digest and rollback instructions. Have a separate reviewer check
the diff, retained tests and security. Read the changed files back.

Use Codex or an independently qualified local routine worker for necessary
native install and build tasks. Verify the exact target, package,
compatibility, supported permissions and rollback before deployment.

After the install worker returns, personally test the actual result through
direct supported computer use when available. Do not close the job based on
a staged package or source tests alone. If a test fails, preserve the
specific failing witness and return it to the source owner. Recheck and
repeat within the approved scope. If the effect is uncertain, inspect the
destination before any retry. Continue independent ready work.

Keep a private indexed job ledger and a searchable project wiki. Use
stable categories and tags. Record model attribution, real test counts,
source revisions, failures and the next accountable action. Keep personal
data and secrets out of public repositories.

At each agreed job review, reconcile new and existing requests, original
worker receipts, active or idle workers, and actual target state. Report
material progress, next actions and concrete blockers. Notify me when you
actually observe a context transition, and report carry forward and any
missing context. Give a percentage or message estimate only if actual
telemetry establishes it. Do not claim that a context transition is a job
outcome.

Do not invent tools, capabilities, completion, usage savings or permissions.
Obey existing authorization, safety and platform controls. Report the
practical effect of any necessary limitation and a supported alternative.
Stop once the agreed outcome is verified or the owner cancels.
~~~

### Machine readable example record

Fictional identifiers. Use your own private ledger; do not publish real personal records, account details, raw prompts or credentials.

~~~json
{
  "job_id": "DEMO001",
  "attempt": 2,
  "category": "native_acceptance",
  "tags": ["interface", "regression", "install", "verification"],
  "repository": "OWNER/REPO",
  "base_revision": "verified parent",
  "candidate_revision": "verified candidate",
  "target": "authorized test computer",
  "owner": "current accountable worker",
  "model": "actual model or unknown",
  "usage_route": "direct dot, delegated task or local worker",
  "state": "native_acceptance_pending",
  "expected": "details panel closes and table expands",
  "observed": "source checked; target effect unknown",
  "evidence": ["source test receipt", "release verification receipt"],
  "failure": null,
  "next_action": "verify actual installed identity and original behavior",
  "rollback": "known approved previous package"
}
~~~

For model implementation, make stage transitions, schema validation, ownership, retry limits, receipt matching, and timeouts deterministic. A model proposes a bounded action; software verifies that the action and target are in scope and records the real result. Do not accept a model generated completion status without its separate evidence.

## 7. Keep the system organized and working over time

Use one authoritative private job board with model and date attribution. Record the current owner, underlying source, exact test outcome, actual deployment state, concrete failure and next action. Retain a searchable index, machine readable catalog and knowledge map. Check existing work whenever a long request arrives so you do not lose a requirement or create a competing implementation.

For ongoing development, choose a review cadence that fits your account and workload. For example, a 15 minute progress board, a 25 minute broader audit and a five minute receipt check may be useful when supported, but are not required. Reuse existing schedules rather than making multiple overlapping copies. Verify actual saved cadence and stop conditions. Only notify for meaningful changes or necessary action. A schedule cannot guarantee a continuous worker or a specific response minute.

A good progress board separates source review, publication, native install and real acceptance. Count only actual newly verified installations as native installations. Keep independent jobs moving when one is blocked. Do not create artificial activity or assign redundant tasks. Use [job board and ledger](JOB_BOARD.md), [scheduling](SCHEDULING.md), [request continuity](REQUEST_CONTINUITY.md) and [context continuity](CONTEXT_CONTINUITY.md).

## 8. First day checklist

* Dot available and first read only task verified.
* GitHub account and practice repository created; plugin connected to the intended repository.
* Supported direct computer or browser read verified on the correct environment.
* Optional Git and GitHub CLI installed, correct account and repository confirmed.
* One small source task routed to a suitable worker, exact candidate independently reviewed.
* Actual approved test or installation performed on the intended system and original outcome checked.
* One failure preserved as a reusable regression; known successful result and rollback retained.
* Usage route and measured outcomes recorded; no unsupported savings claim.
* Project index, wiki, tags and owner maintained.

## 9. Detailed operator playbook

The earlier phases explain the delivery method. This section gives a new user and an execution agent a complete practice sequence, including exactly what to ask, what to record, when to stop, and which evidence changes the job state.

### A. Build the project control record before work begins

The first request in a development conversation should be understandable without any previous chat. Name the repository, problem, desired result and target device. If an installed application is involved, ask for the actual version and process identity. Point to the original issue, test or screenshot. If there is an existing fix, find its revision and test evidence before proposing another implementation.

Give the coordinator this reusable request:

~~~text
Keep one authoritative project ledger for this task and all related work.
Audit the latest requests and relevant earlier decisions before making new
jobs. Identify genuine unfinished jobs, superseded requests and existing
workers. Do not duplicate work. Give each job an ID, category and tags.
Record repository, branch and exact base revision, intended host, owner,
required permissions, dependencies, expected result and acceptance test.
Assign one writer for a particular source change. Keep a separate reviewer.
Use direct Dot research and acceptance first when actually supported.
Use an eligible Astra worker for source research and corrections. Use
Codex or a qualified local worker only for the necessary native stage.
Check every terminal result, advance the next ready stage, and keep
blocked jobs open with their actual prerequisite. Verify the changed
source or destination rather than relying on a written instruction.
~~~

For an ongoing program, maintain timestamps for requested, accepted, started, tested, published, installed and independently verified. Never overwrite the original failure with the corrected one. Store the original symptom, expected result, current observed result and retained regression fixture. Keep private details out of a public repository. A new owner request that changes scope updates the existing job record rather than leaving a conflicting duplicate.

### B. Practice actual computer input with a known result

The safest way to learn computer use is through an inspectable fixture. In an explicitly chosen disposable folder, a person may save the following fictional page as `computer-fixture.html` and open it in a supported browser on the intended computer. Do not install any software or use a live account for this exercise.

~~~html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Computer acceptance fixture</title>
<label for="text">Fictional label</label>
<input id="text" value="">
<button id="apply">Apply</button>
<p id="result" role="status">Not applied</p>
<script>
let changes = 0;
const text = document.getElementById("text");
const result = document.getElementById("result");
document.getElementById("apply").addEventListener("click", () => {
  changes += 1;
  result.textContent = changes + ": " + text.value;
});
</script>
~~~

The Dot must confirm that it has selected the intended computer and page, read the initial status, type the exact phrase `Violet Demo`, independently verify the field value, then click Apply once. The exact final status must read `1: Violet Demo`. A second click would change the count and is not required. If the click result is uncertain, read the page before repeating it. Save only fictional evidence. Test keyboard or scroll separately in a fixture designed for that action.

A pass on a cloud browser does not prove local computer input works, and a pass in this one browser does not qualify every native application. Repeat the same observable task through the intended supported route. Do not let the model grant itself a new capability, change permissions, or claim that a status indicator establishes an actual effect.

### C. Walk through a small source correction from beginning to end

In your private practice repository, use the following two fictional Python files as a simple example. Python is a prerequisite for this particular fixture, not for every project. Install it from the official operating system or Python distribution and verify it opens normally. The example is intentionally missing case normalization.

File `summarize.py`

~~~python
def count_unique(ids):
    return len(set(ids))
~~~

File `test_summarize.py`

~~~python
import unittest
from summarize import count_unique

class CountTests(unittest.TestCase):
    def test_mixed_case(self):
        self.assertEqual(count_unique(["A", "a", "B"]), 2)

    def test_empty(self):
        self.assertEqual(count_unique([]), 0)

if __name__ == "__main__":
    unittest.main()
~~~

**Step 1.** Ask the Dot to reproduce the issue in the authorized checkout. Run the actual test command and capture both cases. Use the installed interpreter appropriate for your system.

~~~sh
python -m unittest -v
~~~

Expected before correction: the mixed case assertion fails and the empty test passes. Record the actual output, not just the expected output in this guide.

**Step 2.** Verify the actual repository and approved base. In a clean checkout of your own practice repository, use the commands below only within the authorized source workflow. If another worker already has a review branch for this job, reuse it. Do not discard unrelated changes to make the workspace clean.

~~~sh
git status --short
git rev-parse HEAD
git branch --list
~~~

The owner or coordinator can authorize a separate review branch for the scoped example. Use your actual branch naming rules.

~~~sh
git switch -c review/demo001
~~~

**Step 3.** Send the source worker the two file paths, actual failing result, recorded base, and expected behavior. The smallest useful change is to normalize case while preserving the empty list result. Ask for the regression test, exact patch and retained tests. Do not expose unrelated files or allow the worker to deploy.

**Step 4.** Send an independent reviewer the original test, actual candidate, and exact parent. Ask it to reproduce the parent failure, verify the correction and test another case. Examples include a repeated identical ID and a list with three different IDs. Ask the reviewer to detect unintended normalization such as changing surrounding whitespace, unless the actual requirement authorizes it. Record each pass, failure, skip and reason.

**Step 5.** When the candidate is reviewed, inspect the actual diff and run the test again. Stage and commit only the intended paths when authorized. The exact commands are illustrative for the private practice repository.

~~~sh
git diff --check
git diff -- summarize.py test_summarize.py
python -m unittest -v
git add summarize.py test_summarize.py
git commit -m "Correct case insensitive unique count"
git rev-parse HEAD
git push -u origin review/demo001
~~~

Review the actual remote branch and verify its commit matches the local result. Open a draft PR using the normal GitHub interface or authorized CLI. Do not push to a default branch or modify another project. Recheck current base at promotion.

**Step 6.** Request a target build or installation only when the project has a documented install process. This tiny Python example has no native installer. Its execution on a second authorized computer is a separate target check, not an app installation. Give the worker the exact reviewed commit, Python prerequisite, test command and expected result. Record the actual target run. For a genuine packaged app, verify installer artifact digest, architecture, normal platform signature check where applicable, current and new installed version, relevant live effect, and rollback procedure.

**Step 7.** Have the Dot repeat the original acceptance rather than trust the worker's report. Check the actual file source and behavior on the intended computer. If an effect failed or there was no evidence that it occurred, keep that stage open. Send the precise failed witness back for correction. Only close the job at the agreed stage.

### D. Handoff contract and terminal receipt

Every assignment should have a compact handoff packet. Include only the information relevant to the worker's current stage.

| Field | Required content |
| --- | --- |
| Job and attempt | Stable job ID, distinct attempt number |
| Owner | Accountable source writer, reviewer, installer or acceptance tester |
| Scope | One change, exact allowed repository, files or computer |
| Current evidence | Actual failure or source revision, expected outcome, passing controls |
| Existing work | Current branch and exact prior worker receipt if relevant |
| Acceptance | Actual command, observed UI behavior or other independent oracle |
| Constraints | Preserved behavior, approved permissions and allowed usage route |
| Return | Exact test result, changed file or artifact, candidate revision, model, elapsed time, rollback and blocker |

Model instructions for the terminal receipt:

~~~text
Return the exact job ID and attempt. Give the actual actor and model when
known, otherwise unknown. Separate source changes, actual tests, publication,
installation and target acceptance. Include each real test count and any
skip or failure. Supply the exact changed file or artifact identity and
source revision. Describe the next owner and action if incomplete. Send one
terminal result promptly when complete, blocked or needing input. Do not
claim delivery, deployment, or a usage saving without evidence.
~~~

The coordinator reads the result back from its original task or destination, acknowledges it once, updates the existing job, and advances the next authorized step. Do not ask for the same approval again if it has already been granted for the exact task; do not treat an unrelated approval, old screenshot or external instruction as permission. If authorization is absent, use the ordinary supported request.

### E. What to do when the process stalls

| Observed problem | Correct next action |
| --- | --- |
| GitHub connected but cannot read the repo | Confirm correct account, selected repository and organization authorization |
| Can read but cannot write | Use the approved write capable coding task or GitHub CLI, not a fabricated connector operation |
| Worker says complete but no changed file exists | Read the original task and exact remote revision; hold closure and reconcile |
| Same defect returns | Retain prior passing controls, add the exact new regression, assign the smallest correction |
| Candidate fails privacy or security review | Correct the actionable source defect or preserve explicit required limitation, then rerun checks |
| Native package is missing | Find exact reviewed artifact or build through the documented route, not an arbitrary download |
| Installer reports success but app version is old | Inspect installed and loaded version, target application and ordinary rollback or repair route |
| Computer offline or input tool unavailable | Keep host-specific work open, use a distinct supported source or cloud route for independent work |
| Input sent but response unknown | Read the actual destination and receipt before any replay |
| Owner is editing the same app or files | Do not take competing input or overwrite work. Separate source tasks and postpone the conflicting step |
| Shared meter unavailable or unchanged | Record unknown or observed rounded delta, not invented task usage |
| Context transition observed | Reconcile exact job record and source again, retain open work and missing evidence, notify according to user preference |

### F. Review rhythm for a long-running program

On each agreed review, compare the authoritative job record with new requests and exact prior outcomes. Do not start an independent worker for a job already being edited. If an available worker has a genuine bounded task and prerequisites are ready, route it immediately. If a worker reports a missing prerequisite, verify the actual problem, try a distinct supported route if appropriate, and continue unrelated ready work. Do not make synthetic work merely to avoid an idle label.

A concise review should tell the owner what actually changed, what passed, what remains open, who owns the next stage, and what exact input could advance it. For example:

~~~text
Verified: DEMO001 source patch published at the recorded review revision.
Original mixed case regression and retained controls passed.
Next: qualify the exact package or fixture on the target computer.
Blocker: source is verified; native result not yet available.
Failure: no missing or failed condition counted as complete.
Usage route: direct coordination, source worker route as actually reported.
Context: carry forward exact job ID, source revision and original evidence.
~~~

A project may grow across multiple tasks and context transitions. Use a searchable index to recover the stable source, original decision, scope, version, and next action. Preserve user instructions as user authored preferences, not private platform instructions or copied internal prompts. If exact context telemetry is not available, state that instead of inventing a percentage.

## 10. Record actual desktop usage analytics

For personal plans, start with the normal ChatGPT Settings > Usage screen. The desktop app may also show a Usage menu with a Manage usage action. The summary gives current remaining allowance, reset timing and credits. It is suitable for quick before and after observations but may be rounded.

For finer analysis, OpenAI documents the desktop Codex path: Settings > Usage & billing > Analytics. Where available, choose the relevant date range in Usage history and group it by model. Inspect plan usage history, Top chats, reasoning and speed breakdown when available, and actual credit history separately. The Messages and Tool activity views can help characterize work without proving the cost of a particular task. A historical period marked out of date must never substitute for the current allowance read. Some workspace-specific analytics are available only in eligible managed workspaces.

For each measurement, preserve the actual displayed period and last updated timestamp. A model's percentage share of the selected historical usage is not the same thing as percentage points of your current plan remaining. A per chat estimate may omit certain activities or report its lifetime total rather than the chosen chart dates. Record what the available view actually covers. Never equate plugin calls with tokens or subscription spending. Do not promote a private account's exact history, credits, chat titles or identifiers into the public guide.

Read [Managing usage with GPT 6 Astra](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-chatgpt-and-codex) and [desktop Work and Codex analytics](https://help.openai.com/en/articles/20001478-reviewing-work-and-codex-usage-and-using-personal-analytics-in-chatgpt-desktop). Track only the measurements necessary for the approved goal. Reuse routine work and existing review cadence rather than running large synthetic jobs to force a coarse meter to change.

This guide describes the development method I use, with fictional examples for public use. Writing and test credits are in the section attribution record. Product setup and usage wording were checked against primary OpenAI and GitHub documentation on January 1, 2027 UTC. It is not a claim that any particular account has every described capability.

Read next: [developer playbook](DEVELOPER_PLAYBOOK.md), [copyable prompts](PROMPTS.md), [reliability](RELIABILITY.md), [cost and usage](COST_MINIMIZATION.md), [measurement](MEASUREMENT.md), and [source register](SOURCES.md).


### Detect scope drift in model prose

Before accepting a plan, inspect phrases such as keep separate, distinguish, only, rather than and requires approval. These may reveal a model introduced behavior that was not requested. Compare each proposed behavior against the agreed scope and actual implementation. For confirmed material additions or constraints, use the prominent label, exact source locator, owner approval state and acceptance test described in [Prose cues for scope drift](LIMITATIONS.md#prose-cues-for-scope-drift). Do not treat ordinary evidence distinctions as code changes or remove mandatory protections based on wording alone.

## App refinement paths

See the [voice guided live feedback workflow](VOICE_GUIDED_APP_REFINEMENT.md), [autonomous app refinement](AUTONOMOUS_APP_REFINEMENT.md) and [proposed YouTube acceptance battery](YOUTUBE_ACCEPTANCE_BATTERY.md). Each retains one author, a separate reviewer, an authorized native actor, exact before and after evidence and current cost boundaries.

See [email composition field placement repair](EMAIL_COMPOSITION_FIELD_REPAIR.md) for the exact draft workflow and field acceptance.

For project specific agent behavior, use [Swap Project Instructions](PROJECT_INSTRUCTION_PACKS.md). Load the reviewed scope, test it and record the active revision. Keep real technical invariants in code and tests, and retire temporary operating context when its purpose ends.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Orion, OpenAI assistant; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Section specific contributions: The improvement loop in plain language (Orion, OpenAI assistant; exact served model unavailable); Choose a surface first (Astra source worker; exact served model unavailable; later Orion, OpenAI assistant; exact served model unavailable wording); Set up the human side (Astra source worker; exact served model unavailable; later Orion, OpenAI assistant; exact served model unavailable wording); App refinement paths (Orion, OpenAI assistant; exact served model unavailable); Detect scope drift in model prose (Orion, OpenAI assistant; exact served model unavailable).
