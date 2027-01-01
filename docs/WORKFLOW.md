---
type: guide
title: The Dot developer workflow and recursive improvement
tags: [onboarding, github, plugins, computer_use, astra, swarm, codex, local_model, testing, installation, savings, receipts, recursive_improvement]
status: documentation
---
# The Dot developer workflow and recursive improvement

This is a complete setup and delivery playbook for a new account. The goal is to use the Dot as the coordinator and acceptance tester, request specialist source work only where useful, and reserve native deployment for a worker that can actually perform it. GitHub provides one durable source of truth. The loop is driven by observed results rather than instructions that a model may forget.

This is an independent operating method using supported product capabilities. It is not an OpenAI product, a special billing arrangement or a way to bypass access checks.

## 1. Start with a new account

### Set up the human side

1. Create or sign in to your own ChatGPT account. Open [Dots](https://chatgpt.com/dots) and follow the setup prompts if the feature is offered. Choose a name and check the intended workspace. Availability depends on account eligibility, region, workspace and rollout. See [official setup](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot).
2. Install the official ChatGPT desktop app on a computer you intend to connect. Obtain it from [the official download page](https://chatgpt.com/download), not a repackaged installer. Sign in to the same eligible account. Desktop web is also useful when local applications are not required.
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

If your account supports Codex, select Codex in the desktop app or use the supported web surface. Follow [Using Codex Cloud](https://help.openai.com/en/articles/20001545-using-codex-cloud) to create, prepare, test and publish an environment on desktop or web. Select the authorized practice repository and only the dependencies required to run its documented tests. Then start a small task from the published environment. Each new task has isolated working files, and the person using it still needs their own repository permissions. Check the exact branch and remote write route separately. Keep secrets in the environment's supported protected secret mechanism rather than adding them to source. For native work, use the connected computer with the actual OS and required application.

If you use a separate local model or a community computer control component, first verify its origin, license, version, exact package, dependencies and supported registration method. The independent Dots Access companion, Agent Cursor, browser workspace and protected account adapters are distinct from OpenAI Dots. Consult [Dots Access compatibility](DOTS_ACCESS.md) for a verified public package if one becomes available. This guide does not provide private packages, account settings, credentials or an unrestricted control endpoint. If no verified companion is listed, start with the official computer setup above.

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
| Routine install or test on a controlled host | Qualified local model or deterministic installer | Package identity, installed state and observed target effect |
| Native acceptance and diagnosis | Dot directly where supported; otherwise authorized target task | Actual application result and independent oracle |

Astra names describe an available model choice, not a guarantee that a particular account can start a swarm or that every worker route has the same meter. Use the product's supported model and task selector when offered, and allow the coordinator to name the actual worker if a requested variant is unavailable. Never invent a model label, tool, remaining allowance or telemetry value.

A local model uses resources on its host. Measure setup cost, energy, hardware contention, time, errors and repair effort. Reserve expensive usage for work that demonstrably needs it. A simple deterministic program is often better than a model for a checksum, an exact comparison, a schema test or a receipt.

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

Author: Orion, OpenAI assistant, exact served model variant unavailable. This document describes an owner reported development method with synthetic public examples. Product setup and usage wording were checked against primary OpenAI and GitHub documentation on January 1, 2027 UTC. It is not a claim that any particular account has every described capability.

Read next: [developer playbook](DEVELOPER_PLAYBOOK.md), [copyable prompts](PROMPTS.md), [reliability](RELIABILITY.md), [cost and usage](COST_MINIMIZATION.md), [measurement](MEASUREMENT.md), and [source register](SOURCES.md).
