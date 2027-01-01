---
type: guide
title: Manual approval and autonomous work
id: GUIDE39
tags: [autonomy, approvals, guardrails, beginner, permissions, safety, automation, antifeatures, initial_interview, wallet, payments]
status: documented_workflow
---
# Manual approval and autonomous work

Imagine asking a Dot to look for jobs while you are at work. It finds a good opening and prepares an application. You want it to keep searching instead of stopping to ask permission for every ordinary step. At the same time, you do not want it to send incorrect information or apply to the wrong employer.

You can often reduce these interruptions by giving the Dot a clear task and permission to handle routine actions within that task. Some actions still need your involvement. This guide explains the difference, what you can change, and what you can do when the Dot gets stuck.

## Table of contents

* [Start with an interview](#start-with-an-interview)
* [Choose how much you want to review](#choose-how-much-you-want-to-review)
* [Why does Dots keep asking me to approve things?](#why-does-dots-keep-asking-me-to-approve-things)
* [Where to review the controls](#where-to-review-the-controls)
* [Let your Dot prepare purchases](#let-your-dot-prepare-purchases)
* [What can go wrong with autonomous work?](#what-can-go-wrong-with-autonomous-work)
* [Unrequested restrictions and real guardrails](#unrequested-restrictions-and-real-guardrails)
* [Give the Dot a clear autonomy instruction](#give-the-dot-a-clear-autonomy-instruction)
* [Instructions for the AI](#instructions-for-the-ai)
* [Contributors and verification](#contributors-and-verification)

## Start with an interview

Think of this as training a new assistant. Have a conversation about what you want done, the information it needs, the goal and the decisions it should make on your behalf. You can talk by voice, attach documents or give it useful links. It can read those materials first and ask about what is missing.

1. Explain the goal and what a good result looks like.
2. Share the documents and information relevant to the task.
3. Let the Dot ask the remaining questions together so you can answer them in one sitting.
4. Agree on reasonable defaults and decisions it may make independently.
5. Ask it to save the confirmed answers, their sources, your preferences and the agreed scope in a private record it can retrieve later.
6. Try the task and check the first result. Add useful answers or correct the record as you go.

For example, if you want the Dot to manage your job search, it needs your resume, location preferences, salary target, verified qualifications and the kind of work you want. Once it has those facts, it can stop asking you about them on each job.

The same interview works for organizing documents, arranging meetings and developing software. The [career interview example](CAREER_INTAKE_BY_VOICE.md) shows the process in more detail.

### Use this for any ongoing goal

| Goal | Information worth providing once | What you can delegate |
| --- | --- | --- |
| Find and apply for a job | Resume, work history, salary, locations, preferred job types | Search, prepare suitable applications and submit routine ones where supported. |
| Plan trips | Preferred dates, airports, budget, seating and hotel preferences | Compare options, prepare bookings and watch for changes. |
| Buy household supplies | Size, brand preferences, delivery needs and spending limit | Research, compare, choose suitable items and prepare checkout. |
| Manage an inbox | Common requests, writing preferences and approved recipients | Organize and draft replies; send routine messages where authorized and supported. |
| Improve an app | Project files, requirements, target computer and tests | Reproduce problems, coordinate fixes and test results. |

You can save a different interview for each long running goal. Your Dot can reuse relevant answers without mixing private information between unrelated projects.

### When it runs into a new question

| Situation | What the Dot can do |
| --- | --- |
| The answer is already in your documents or saved profile. | Retrieve it and continue. |
| A routine choice is unclear but you approved reasonable defaults. | Make the best supported choice, save its basis and tell you in the next summary. |
| New information is missing or the decision would materially change the task. | Ask about that item and continue independent work in the meantime. |
| The action requires your personal declaration or a provider confirmation. | Prepare the rest and let you complete the required step. |

Try saying:

> Interview me about this job. Read my relevant files first, group the remaining questions, and save my confirmed answers privately. Use the reasonable defaults I approve for routine choices. Tell me what you inferred and ask only when you need a new fact or a decision I have not delegated.

## Choose how much you want to review

| Mode | What happens | Example |
| --- | --- | --- |
| Manual approval | The AI prepares a result and asks before the specified action. | Review each message before it is sent. |
| Review first | Try a few examples, correct mistakes and examine the results. | Inspect the first few job application drafts. |
| Autonomous within a defined scope | The AI carries out supported routine actions within the instructions you authorized. It asks only when something falls outside that scope or requires your involvement. | Process messages from one approved test inbox using your rules. |
| Autonomous monitoring | The AI checks results over time and tells you when a new failure or decision appears. | Watch an app for a known problem and run the same test again if it returns. |

The aim is useful autonomy, not unlimited access. A well tested routine can run without a person confirming every step when the provider, app, workspace and task permissions support it. You can start with review mode and move toward that workflow when the results are reliable. You can pause it or narrow the instructions at any time.

## Why does Dots keep asking me to approve things?

In my experience, Dots can interrupt a workflow with repeated questions or approvals, even when I want routine work to continue. A request for approval can also leave a task waiting until the person returns. The frequency has not been measured across accounts; it depends on the task, model, app, account and settings.

One anonymized observed example from January 1, 2027 UTC: two existing local coding tasks remained waiting for approval across repeated checks. Independent cloud source fixes could still move forward, but the actual computer changes could not be verified. These are two real waiting states, not an approval frequency benchmark or proof that every action needs approval. This is why a job board should show which task needs the person and which tasks can continue.

People often call the rules and safeguards that control an AI's actions guardrails. There are several different reasons an AI might ask:

| What you see | What it may mean | What you can do |
| --- | --- | --- |
| It asks again for a detail you already supplied. | It lost context or did not check the stored information. | Ask it to read the saved profile or job record first. Correct and test the routine. |
| It asks before a routine action you already authorized. | A saved instruction may be missing, the request may be ambiguous, or a provider approval may still apply. | Identify the exact action and inspect the actual rule. Use supported scoped settings where available. |
| A program opens an approval prompt. | The program or operating system may require separate permission. | Read the prompt, check the app and target, and decide whether to allow it. |
| A site requires sign in or identity verification. | The site needs you to prove access. | Complete the site's normal supported process and let the AI resume the original job. |
| A tool is unavailable or access is denied. | The app, computer or workspace may not support that operation. | Check its official settings and choose a supported alternative. |
| A feature you requested is disabled in your own app. | The model may have added an unwanted restriction, or a real requirement might apply. | Ask for the reason and the actual code that controls it. Test the original requested behavior. |

A setting that allows routine actions does not automatically grant every app, website or operating system permission. Do not assume one approval applies to another account or device.

## Where to review the controls

1. Open your Dot profile and check the connected computers and apps.
2. In the desktop app or website, open Settings, Personalization and Permissions. Look for Custom rules. On mobile, look under Customize for the rules or Behavior options available to you.
3. Select the action you want to manage. The documented choices include taking a specified action without asking, taking it when you request it, asking first, and handing it back to you.
4. Review the plugin's own account and allowed actions. A rule in the Dot does not automatically change plugin permissions.
5. On the desktop computer, check Settings and Computer Use. You can review apps previously allowed for future use. For Codex or system prompts, inspect the actual task and its permission request.
6. Run one small harmless test and check what happened. If the AI still pauses, ask which exact condition is waiting for you. Do not repeatedly start a new task to get past the prompt.

See [official Dot controls](https://learn.chatgpt.com/docs/dots/controls), [computer and app access](https://learn.chatgpt.com/docs/dots/computers-and-apps) and [Computer Use](https://learn.chatgpt.com/docs/computer-use). Labels and feature availability may change. These options are for supported actions; they do not override required confirmations, site verification, workspace restrictions or system permissions.

## Let your Dot prepare purchases

Your Dot can find products, compare prices, prepare a reservation or take you to checkout. You can tell it your budget, delivery preferences and other purchasing rules during the interview.

ChatGPT Wallet allows eligible US Plus and Pro users with a Dot to save a card through a secure form and approve purchases from their conversation. Each Wallet payment requires your review and biometric approval. Once you approve, the Dot can finish checkout and check the merchant confirmation. As of January 1, 2027, the official help page reports a temporary Wallet service interruption; check its current status before relying on it.

1. Ask your Dot to help add a card to Wallet, or open Wallet in ChatGPT Settings.
2. Enter card details in the secure setup form and complete bank verification if requested.
3. Ask your Dot to find and prepare the item or booking.
4. Review the merchant, total, payment card, shipping and any recurring charges.
5. Approve with the biometric prompt on a supported device. Let your Dot check the merchant's receipt.

The [official Wallet guide](https://help.openai.com/en/articles/20001654-making-purchases-with-chatgpt-wallet) explains available cards, devices and approval. [Secure account and file storage](CLOUD_BROWSER_LOCAL_AUTOMATION.md) explains how to keep sensitive information out of ordinary chats and repositories.

## What can go wrong with autonomous work?

An AI can misunderstand a goal, choose the wrong destination, repeat an action after a timeout, submit incorrect information or expose private data. A bug in a timer can send the same reminder twice. A program that replies to every email can create a reply loop. These are practical engineering issues as well as permission questions.

Give the AI an explicit target, clear allowed actions, a limit on frequency and cost, an easy stop control, and a way to check the actual result. Test realistic errors with fictional data before real use. Keep a record of each action and the next step. If an action result is uncertain, check what happened before repeating it.

Autonomy is often useful when a task has a known target and reliable checks. For example, an approved script can organize a test folder and confirm its result without asking at every file. A job application workflow can search and prepare materials continuously, then use routine submission only where the user has authorized the applicable scope and the service supports it. Necessary declarations or provider confirmations remain separate.

## Unrequested restrictions and real guardrails

If you ask an AI to build a program and it quietly adds a new approval screen or disables a normal feature, that can be an unrequested restriction. It can change how your finished program works. We call an unwanted design choice like this an antifeature.

Ask the model to label the actual added behavior clearly, show the project code where it is enforced and explain its effect. If it is a model invented restriction with no necessary purpose, correct it through the normal development process. If it is a documented required safeguard or a real compatibility limit, retain it and explain the supported path. Do not guess that an external control comes from a particular hidden instruction. Use public documentation for external limits and exact code for project owned behavior.

See [unrequested restrictions and limitations](LIMITATIONS.md) for the review checklist and examples. A phrase such as “I need your approval” is a useful cue to inspect the real behavior, not evidence by itself that an approval is unnecessary.

## Give the Dot a clear autonomy instruction

Copy this example and adjust the details for your own supported task:

> Work on the approved test project without asking me to repeat information you already have. Read the existing job list first. Use the actions and files I have authorized for this project. Verify each result and record the next step. Continue ordinary work independently. Ask me only if an important decision, missing permission or necessary confirmation prevents the next step. Stop when the agreed goal is met, a required limit is reached or I ask you to stop.

If you want recurring automation, use [external reminders](EXTERNAL_REMINDERS.md) and [job boards](JOB_BOARD.md). A timer alone does not prove that the AI is working or that a message was delivered.

For a more practical example, read [autonomous job applications and account setup](AUTONOMOUS_JOB_APPLICATIONS.md). It includes an example goal, explicit permissions, routine submission and approval prompts, and a fictional decision fixture.

## Instructions for the AI

Identify the actual authorized action, target, source, recipient, permission and any applicable confirmation. Retrieve relevant saved details before asking again. Reuse a matching supported rule without widening it. Keep independent work moving while one action waits. Record the original attempt and check its actual result before retrying. For product design, identify material unrequested changes by stable ID and retain required protections. Report each unresolved approval or limit in simple language with the exact next step.

For smaller models, use a structured interview record with one goal ID, source references, confirmed answers, approved routine defaults, authorization scope, cost ceiling, required owner steps and a next action. Classify each new question as known, authorized inference, missing material fact or required confirmation. Record the reason for a routine inferred choice. Never turn an inferred personal declaration into a confirmed answer. Keep the record private and update it after a correction.

For payments, treat the shopping or booking goal, merchant quote, owner approval and merchant receipt as distinct states. Use the supported Wallet flow only when available. The person approves each Wallet charge. Never collect card numbers or verification codes in ordinary text. Continue independent work if approval is pending.

Source writer: Orion, OpenAI assistant, exact served model unavailable. Official product references checked January 1, 2027 UTC. This is a guide and example workflow, not a new permission setting, live automation or quantified approval frequency study. See [cost and usage](COST_MINIMIZATION.md) for current costs.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Orion, OpenAI assistant; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
