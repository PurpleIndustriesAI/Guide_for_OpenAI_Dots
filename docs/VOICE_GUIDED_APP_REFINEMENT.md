---
type: guide
title: Voice guided live app refinement
tags: [voice, live_feedback, desktop, recursive_harness_improvement, cost, acceptance]
status: documented_workflow
---
# Voice guided live app refinement

Imagine talking to your AI while looking at your app: you point out a confusing button or broken screen, it captures the issue and sends the right details to a worker. After the fix, you and the Dot can check the same screen again. This is how live feedback becomes a verified improvement.

**Use case VG01.** This is a practical workflow for a developer, designer or owner who wants to talk through a running app while a Dot coordinates the changes. Keep what you said, what changed in the code and what actually works in the app as separate records. The procedure is proposed; no new Voice session or live app test was executed for this guide.

Product sources checked January 1, 2027 at 05:41 UTC. Before each session, check the current account, client version, available models, selected computer, permissions, usage and reset time. The session date and elapsed time belong in the receipt, not an assumed benchmark.


This is an instructional walkthrough for live app refinement. The specific example below is not a measured deployment.

## Table of contents

* [Human setup](#human-setup)
* [A complete example](#a-complete-example)
* [Copyable coordinator and local worker instructions](#copyable-coordinator-and-local-worker-instructions)
* [Products, models and cost](#products-models-and-cost)
* [Feedback record and privacy](#feedback-record-and-privacy)
* [Contributors and verification](#contributors-and-verification)

## Human setup

1. Open the current ChatGPT mobile app, desktop app or desktop browser with access to Dots. Open your Dot and select the phone button if available. Type links or an image in the conversation while speaking if that is clearer. The [official Dot call guide](https://learn.chatgpt.com/docs/dots/channels) documents calls and text together; assigned work can continue after the conversation ends.
2. Open the target app separately, identify its version and exact project revision, and use the normal computer connection and permissions. Cloud work and connected desktop work use separate routes. [Computer setup](https://learn.chatgpt.com/docs/dots/computers-and-apps) covers the connection and separate tasks.
3. Agree which person or agent controls the active app. On Windows, desktop Computer Use occupies the foreground session; avoid simultaneous keyboard or pointer input. On macOS, scoped background use may be supported. See [Computer Use](https://learn.chatgpt.com/docs/computer-use). A voice call alone does not give the Dot control of the visible app or guarantee simultaneous screen access.
4. If using ordinary ChatGPT Voice rather than the Dot call surface, eligible iOS and Android accounts may have camera or screen sharing; those controls are rolling out separately from audio. Use a screenshot or an annotation where actually available if sharing controls are absent. Never infer continuous viewing. Current official guidance lists camera and screen sharing on eligible normal mobile Voice conversations; desktop, web and Dot calls do not inherit those mobile sharing controls. [Voice documentation](https://help.openai.com/en/articles/20001274-chatgpt-voice) also documents desktop Voice coordination in Work and Codex. Keep normal on screen approvals and existing app permissions.

## A complete example

Your role: describe the desired app behavior, authorize the intended target, and retest the actual result. Expected result: a verified correction that preserves existing controls.

Say: “In my test app, clicking Hide details leaves a blank strip at the right. I want the full list to use that space, with the details button still visible. Preserve the other controls and show me the result before changing anything else.”

The coordinator records an actual screenshot or an exact visible state only if it can observe it. When it cannot, label it as a report awaiting direct verification and request the smallest relevant screenshot or reproduction from the authorized app. Do not expose unrelated windows. For each spoken change, capture a stable job ID and confirm the desired behavior in short positive terms:

| Field | Fictional example |
| --- | --- |
| Desired outcome | List expands into the space while the details button remains visible |
| Current observation | You see a blank strip after hiding details; direct verification pending |
| Expected and negative case | Hide and Show both work; blank strip must disappear |
| Original source | Exact repository revision and affected component, still to be verified |
| New evidence | Before and after screenshot or accessibility and layout measurement |
| Acceptance | Same test app and window, no lost controls, fresh real walkthrough |
| Scope | One sidebar behavior; no unrelated design or setting changes |

Give the source worker one precise job with the exact repository revision, observed failure and expected behavior. Ask it to return the original failing assertion, minimal source change, changed file hashes, test output, rollback and untested scope. A distinct reviewer reproduces the failure and checks the correction with fresh controls. The coordinator routes only the native work needed to Codex or a proven local worker, then reads the actual installed version and reruns the same UI flow. A source test passing does not close a native UI ticket.

While the source work runs, the owner can describe another small change. Capture it as a separate job or a stated amendment. Keep one writer for the component and one actor for the UI. Do not silently combine revisions or let spoken instructions replace the source and receipt record. Once the new build is available, ask the owner to try Hide and Show again and record their actual feedback. If the owner is unavailable, retain the native acceptance state and the pending human review separately.

## Copyable coordinator and local worker instructions

~~~text
Capture the positive user goal first. Record which observation is mine
and which is directly observed. Identify the exact source and device.
Assign one reproducible correction to an independent source worker.
Confirm the original failing test, changed file hashes and rollback.
Ask another reviewer to verify the same case and a fresh negative case.
Install only the reviewed compatible source through an authorized route.
Repeat the exact UI action. Read back the actual application state.
Ask me to retest; record the actual result. No duplicate effects.
~~~

For Qwen 4 35B, issue one task only. Say exactly which window, control and target state to inspect, which output fields to return and what to do if any control is missing. Keep its permission scope narrow; prefer deterministic layout measurements and explicit expectations over a subjective claim that the app is better. See [the Qwen and source correction case](AUTOMATION_BOT_CASE_STUDY.md). Do not claim that an unobserved model or a new harness is qualified.

## Products, models and cost

Published US monthly prices checked at the time above: ChatGPT Plus $20 and Pro 100, Pro 200 and Pro 500 at $100, $200 and $500 respectively. See [Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus), [Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers) and [current pricing](https://chatgpt.com/pricing/). These are plan charges, not a measured cost for this case. Eligibility depends on region, plan and workspace.

| Route and model | Current billing boundary |
| --- | --- |
| Direct Dot call or text | The exact serving model is recorded only if exposed. Pro and Business Premium Dot conversations do not count against ChatGPT usage limits under the published [Dots policy](https://learn.chatgpt.com/docs/dots). Deeper work and separate delegated tasks have their own applicable limits. Plus access is rolling out. Confirm its account limits. |
| Ordinary ChatGPT Voice, Live 1.2 on eligible Plus or Pro | Different from the Dot call surface. Ordinary Voice can draw on shared usage. If paying for desktop Voice with eligible credits, the published rate is 1.25 credits per connected minute. Tasks started by voice can add their own usage. Free and Go use Live 1.2 Quip audio in the documented experiences. |
| Upstream source and independent review | If GPT-6.3 Astra is available through Work or Codex, select it or record the actual model. Separate tasks and agent tokens count under applicable Work or Codex rules. Standard purchased credit rates are 200 input, 10 cached input, 1000 output per million tokens. |
| Native implementation and test | GPT-6.2 Sol in eligible Codex is one option. Standard purchased credit rates are 50 input, 2.5 cached input, 250 output per million tokens. |
| Existing local Qwen 4 35B route | Exact loaded model and provider version must be verified; no assumed cloud credit charge and no claim of zero cost. Track local compute, electricity, host time and any remote provider fees separately. |

The [official rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) sets credit rates and speed rules. Pro ordinary Voice uses the weekly shared allowance; Plus shared usage is rolling out and has applicable five hour and weekly windows. Review the actual account meter and notice. A plan fee, a rounded usage reading, a calculated hypothetical credit charge and a measured task cost are different things. Actual task cost and duration remain unknown for VG01. No paid test was started.

## Feedback record and privacy

With explicit owner consent, retain only the necessary structured feedback in the authorized private project: observation date and UTC time, intended state, agreed scope, relevant artifact reference or hash, revision, actual model and tool, source and native timing, completion status, reviewer, owner feedback and next action. Do not create a separate raw recording or transcript archive. Do not publish original prompts, audio, screenshots, private paths, host identities or account information. Public examples use fictional content; publish an anonymous real aggregate only after explicit approval and review. Consult the [Voice data and controls guide](https://help.openai.com/en/articles/20001274-chatgpt-voice) for product retention and sharing settings.

The session is complete when the reviewed change is verified through the intended app and the remaining owner feedback has been recorded. End the call whenever appropriate; use the actual task controls to stop assigned work if necessary.

Source writer: OpenAI assistant, exact served variant unavailable. Proposed workflow only. See [autonomous equivalent](AUTONOMOUS_APP_REFINEMENT.md), [YouTube acceptance battery](YOUTUBE_ACCEPTANCE_BATTERY.md), and [machine readable use case register](APP_REFINEMENT_CASES.json).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: OpenAI assistant; exact served model and worker label unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
