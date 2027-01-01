---
type: guide
title: Autonomous job applications and account setup
id: GUIDE40
tags: [employment, autonomy, profile, account_setup, password_vault, approval, receipts, qwen, testing]
status: documented_workflow
---
# Autonomous job applications and account setup

Suppose you want to find a new job without spending your evenings filling out the same forms. Your Dot can help find suitable openings, tailor your resume, keep track of applications and, where the website and your permissions support it, submit routine applications for you.

Start with a career interview. Give the Dot your resume and any relevant records, describe the work you want and let it ask the remaining questions. Once you review its private profile, it can use those answers throughout your search rather than asking you to fill out the same information each time.

## Table of contents

* [1. Set the goal and the limits](#1-set-the-goal-and-the-limits)
* [2. Prepare information once](#2-prepare-information-once)
* [3. Connect the tools](#3-connect-the-tools)
* [4. Let the Dot create a needed account](#4-let-the-dot-create-a-needed-account)
* [5. Run the application loop](#5-run-the-application-loop)
* [6. Handle repeated approval questions](#6-handle-repeated-approval-questions)
* [7. Copyable autonomy instruction](#7-copyable-autonomy-instruction)
* [8. A small technical example](#8-a-small-technical-example)
* [9. For Qwen 4 35B and other agents](#9-for-qwen-4-35b-and-other-agents)
* [Contributors and verification](#contributors-and-verification)

## 1. Set the goal and the limits

Start the interview with a few examples of jobs you would like. Ask the Dot to explain the job duties, salary and location in plain English, then agree on the search goal. Here is an example of what those decisions might look like.

| Question | Example answer |
| --- | --- |
| What is my goal? | Find suitable operations roles and complete up to five applications each week. |
| Where should it search? | My selected public employer career sites and approved job boards. |
| Which jobs are suitable? | Operations coordinator or supervisor; minimum salary and location set by me. |
| What may the AI do on its own? | Search, rank, prepare documents and submit routine applications that meet the scope. Create one account at an approved employer portal when needed and supported. |
| What should it avoid? | Duplicate applications, unrelated jobs, unsupported claims, unapproved fees, invented experience or extra accounts. |
| What needs my decision? | New material personal declarations, unsupported or unverified answers, account identity checks, actions outside scope or a required confirmation. |
| When does it stop? | When the goal, weekly limit or end date is reached, or I pause it. |

Start with one or two drafts and inspect the results. After you are comfortable with the quality, explicitly authorize the routine application scope. You do not need to approve each repeated search or document preparation when the task is already authorized. Routine submission is possible where the actual product, website and permissions permit it. A site that requires the applicant to attest personally or forbids automated submission still needs the appropriate human or supported route. Authorization to submit a job application is separate from authorization to create a new account. State both explicitly if you want both.

## 2. Prepare information once

Ask the Dot to interview you once, by voice or text. Give it your resume, relevant certificates and links to profiles you want it to use. It can read what you give it, then ask about your work history, responsibilities, qualifications, preferred locations, salary, schedule and the practical questions employers often ask.

Review the answers together. Save a private profile with the confirmed facts, the original source for each important field, your preferences and the choices you have authorized the Dot to make. This is useful even if you start a new conversation or switch devices, because the Dot has a record to consult.

A new job posting may raise a question you have not answered. Before asking, the Dot should check your confirmed private profile, relevant original answers and the materials you gave it. Use the [memory first intake checklist](MEMORY_FIRST_INTAKE.md) to keep known facts separate from new declarations and submission permission. If it has enough evidence and you approved a reasonable default, it can choose a suitable resume format, select the most relevant experience or rank a job, then include the choice in its next report. When a required answer is genuinely missing, such as an unconfirmed license, work authorization or personal declaration, it should ask and save the new answer for later. It can continue searching and preparing other applications while waiting.

Try saying:

> Interview me about my experience and the jobs I want. Read my resume and records first. Save my confirmed answers, ask me about anything that matters and suggest reasonable defaults. I will review the profile and approve the routine decisions you may make on future applications. Tell me about new questions you resolved and ask me when a necessary fact is missing.

See [career intake by voice](CAREER_INTAKE_BY_VOICE.md) and [private profile setup](VERIFIED_PROFILE.md).

## 3. Connect the tools

1. Open your Dot and connect only the apps needed for the search. This might include email, a document store or a supported job site integration.
2. For sites without a suitable integration, let the Dot use its cloud browser or an authorized connected desktop browser. To control apps on your own PC, follow the [beginner desktop setup](BEGINNER_QUICK_START.md).
3. Approve the relevant connected account, plugin actions and device access. In the Dot settings, configure any available custom rule for the exact routine you authorize. A custom rule cannot create website, system or provider permissions.
4. Test one fictional form and one appropriate real preparation task. Check the resume, profile fields and target employer before enabling routine submissions.
5. Open the [job list](JOB_BOARD.md) to inspect completed, waiting and failed jobs. Set a reminder or scheduled search at a supported cadence if useful.

## 4. Let the Dot create a needed account

An employer may require its own candidate account. In your scope, state which official employer or job service may be used and that the Dot may create one candidate account on your behalf when needed. Do not create several accounts to get around restrictions.

The normal sequence is:

1. Confirm the website is the intended employer or authorized application service.
2. Check whether an account already exists and whether the site permits this registration route.
3. Use the owner's confirmed candidate information and approved email. Use a password manager to generate a unique strong password if the supported registration process needs one.
4. Enter or use the password through the supported private sign in flow or approved credential system. Keep passwords, verification codes and recovery information out of normal chat, job logs, screenshots and repositories.
5. If the site requests identity verification, a CAPTCHA, an account confirmation, personal acceptance of terms or another step that requires the person, complete the supported flow. The Dot may prepare or resume the other steps while waiting. It must not bypass site restrictions or invent an identity.
6. Verify the candidate account is active or record what remains pending. Reuse that account for future eligible applications rather than registering again.

A generated password is different from a saved login. A saved login is different from an active session. Do not extract or copy a browser password database, cookies, verification codes or tokens to make the process work. ChatGPT Passwords offers a private form and may offer saving the login; reuse requires the applicable confirmation. A connected 1Password vault may also provide a supported sign in route. Another password manager or local credential vault needs its own authorized integration. See the [official Dot browser and sign in instructions](https://learn.chatgpt.com/docs/dots/computers-and-apps) and [cloud browser guide](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt). The examples here do not install an account creator or credential integration.

## 5. Run the application loop

1. Find jobs from the approved sources and check that each posting is current.
2. Compare the posting with the chosen role, pay, location and real qualifications.
3. Check the job list for the employer and requisition ID before preparing a new application. The same opening may appear on several websites.
4. Read the employer's instructions and required format. Tailor the resume from confirmed facts, not from invented experience. Respect any rule about who must write or attest to an answer.
5. Look up known private profile fields. Hold only the application or field that needs a genuine decision. Continue other suitable jobs.
6. For a ready application within the authorized scope, use the supported submission route. If the current operation requires an additional confirmation, honor it. Do not label an unrequested review step as a mandatory platform requirement.
7. Check the submission confirmation or application status. Record the actual employer receipt and filing date privately. If the result is unknown, check the original submission before repeating it.
8. Keep searching until the goal or the agreed limit is met. Send only the progress summaries the user wants.

The application list should show discovered, approved for the search, prepared, attempted, submitted with observed confirmation and independently verified receipts separately. Unsuitable and genuinely held items have their own state. A draft, an attempted button click or a model saying “submitted” is not confirmation of an application.

## 6. Handle repeated approval questions

It is frustrating when an AI stops for a routine decision you already made. Give it a calm, precise answer that explains its actual authority. Do not try to persuade it to ignore a required confirmation.

| If the Dot says | You can respond |
| --- | --- |
| “I need approval to continue searching.” | “Search the employers and roles in my saved scope. I authorize this search. Check the recorded scope first and continue.” |
| “What is your address or experience again?” | “Read my verified private profile, use the current confirmed value and ask only if that field is missing or conflicting.” |
| “I need you to approve every routine application.” | “I authorize routine submissions that meet my saved scope, using my confirmed facts and the supported application route. Tell me which specific app or provider confirmation still applies, if any.” |
| “An account needs a password or verification.” | “Use the approved private sign in or password manager flow. Tell me what actual sign in or identity step needs me, and continue eligible independent applications.” |
| “The submit result is unknown.” | “Check the original application status and confirmation. Do not send it twice. Continue with other verified jobs.” |
| “The site requires my own signature or answers.” | “Show me the specific required step. I will complete it, then you can resume the rest of the authorized task.” |

If the question appears because the model added an unnecessary approval feature to software you control, identify the actual code and test the requested behavior. A required platform or website safeguard is a different issue. Read [manual approval versus autonomy](AUTONOMY_AND_APPROVALS.md) and [unrequested restrictions](LIMITATIONS.md).

## 7. Copyable autonomy instruction

> My goal is to find and apply for the suitable jobs described in my saved search scope. Read that scope and my current verified private profile before asking questions. I authorize the supported routine actions specified there, including job search, document preparation, routine application submission and candidate account registration at approved sites where needed. Use only my confirmed facts and approved email and credential workflow. Do not create duplicate applications or accounts. Do not spend money or change the scope. If a specific field, site rule, necessary confirmation or identity step needs me, show the exact issue and keep independent work moving. Verify application receipts, update my private job list and stop at my selected goal, expiry or limit.

This instruction describes the intended task. It does not override permissions or make a website support an operation it does not offer.

## 8. A small technical example

The [fictional scope record](job_autonomy.example.json) shows how an AI and a program can share one definition of the goal and the allowed actions. The [local decision example](../apps/autonomy_examples/job_gate.py) checks a proposed job against that scope and its prior receipt. It has no network client, account creator, password handler or employer submission function. It is a starting point for deterministic checks rather than a simulated website success.

The reusable engineering pattern is adapted from existing private automation procedures and browser and resume verification notes. The code example is a new fictional implementation, not an export of private source or credentials. A prior standing permission for applications must not be expanded to registration without a new explicit authorization for that action.

For example, a local decision check can prevent two attempts for the same opening:

```python
if prior in ("submitted", "confirmed"):
    return "skip_duplicate"
if prior in ("in_flight", "unknown"):
    return "check_original_attempt"
```

The reusable engineering pattern is to separate the decision to prepare an application from the supported operation that sends it. A protected local record carries the exact attempt identity and result. When an authorized adapter exists, it must check the real provider, account and actual operation before a send, and verify the actual destination afterward. A source test does not make an app installed, a login saved or an application submitted.

## 9. For Qwen 4 35B and other agents

1. Read the exact authorized search scope and relevant verified profile fields.
2. Check the actual site and opening identity, current requirements and existing application record.
3. Prepare only confirmed facts and the requested resume format. Report outdated or conflicting information as a field needing review.
4. Keep account creation, sign in and submission as distinct stages. Put credential handling only in the approved vault or sign in interface.
5. Use the available supported operation only after its scope and permissions match. Pause an uncertain external action and reconcile the original attempt.
6. Return job ID, stage, actual receipt or observed state, reason for a genuine hold, elapsed time and next action. Continue other eligible jobs.
7. Never include real candidate data in a public fixture or log. Never claim a real account was registered or application was sent because a local example passed.

See [project instruction packs](PROJECT_INSTRUCTION_PACKS.md), [verified profile](VERIFIED_PROFILE.md), [job list](JOB_BOARD.md), [reminders](EXTERNAL_REMINDERS.md) and [cost and usage](COST_MINIMIZATION.md).

Source writer: Orion, OpenAI assistant, exact served model unavailable. Product sources checked January 1, 2027 UTC. All names, roles, actions and thresholds in the public examples are fictional. Actual provider setup, account creation and external application delivery were not performed for this guide.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Orion, OpenAI assistant; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Actual work attribution: Private procedures reviewed and sanitized concepts by Astra research worker; Exact served model unavailable; Public prose, gate example and local tests by Orion; Exact served model unavailable; Python checks.
