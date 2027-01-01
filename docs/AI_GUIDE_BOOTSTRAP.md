---
type: guide
title: Use the guide in your AI chat
id: GUIDE43
category: Getting started
tags: [guide_link, onboarding, routines, learning, goal, retrieval, agent_instructions]
status: documented_and_read_only_tested
---
# Use the guide in your AI chat

The easiest way to start is to hand the AI this guide and tell it what you want done. You can ask it to pick the appropriate routine, explain the steps as you go and help you accomplish a goal. You do not need to learn every feature first.

## Table of contents

* [Start in a minute](#start-in-a-minute)
* [What your AI should show immediately](#what-your-ai-should-show-immediately)
* [Pick a routine](#pick-a-routine)
* [A real test of using the guide link](#a-real-test-of-using-the-guide-link)
* [Testing the immediate welcome](#testing-the-immediate-welcome)
* [Instructions for the AI](#instructions-for-the-ai)
* [Contributors and verification](#contributors-and-verification)

## Start in a minute

1. Open a conversation with your Dot or other AI that can read a public web link.
2. Paste the following prompt and add your goal.

> Read https://github.com/PurpleIndustriesAI/Guide_for_OpenAI_Dots. Introduce the guide right away and recommend three useful routines for my current work. Use relevant context you already have access to. If you do not know my projects, offer three useful starting options. Help me choose one and start it, teach me while we work, and retain the useful answers.

3. Ask it to tell you which routine it found. If the chat cannot read the repository, attach the relevant Markdown pages or the repository archive instead.
4. Connect any apps or computer that the task actually needs. For a complex task, start with the initial interview. For a simple question, begin immediately.

For example, ask "Help me organize my inbox and draft replies without sending anything." The AI can read the inbox guide, help you decide which messages need action and prepare draft replies.

## What your AI should show immediately

When you paste the link and prompt, the first response should explain the guide in a few useful sentences and offer a short menu of routines you can start right away. The AI can use the projects, files and goals you have already shared with it to make those choices relevant. It should not need to read unrelated personal information.

For example, suppose you have mentioned an app that needs repair, an ongoing job search, and several documents you need to organize. The AI could introduce the guide like this:

> This guide teaches us how to turn me into an ongoing assistant rather than starting over with each question. Based on what you are working on, I suggest starting with one of these:
>
> 1. Fix your app: reproduce the error, have coding workers patch it, then retest it with you.
> 2. Make your job search easier: interview you once, save your profile and set your search goals.
> 3. Organize your documents: identify useful files, build an index and verify the result.
>
> Which would you like to start? If I already have enough information for the chosen routine, we can begin now.

If you are starting a new account, the AI can instead offer a calendar or inbox task, an initial interview for a goal, or a simple software project. You can also give it your own goal in the same message and skip the menu. The guide is a way to get to work, not an extra setup ritual.

## Pick a routine

| What you want | Page to use |
| --- | --- |
| Set up an AI assistant or connect your computer | [Beginner quick start](BEGINNER_QUICK_START.md) |
| Let the Dot manage any ongoing goal | [Interview and autonomy](AUTONOMY_AND_APPROVALS.md) |
| Sort email, documents, meetings and reminders | [Everyday workflows](EVERYDAY_WORKFLOWS.md) |
| Find work and prepare applications | [Job search and career intake](AUTONOMOUS_JOB_APPLICATIONS.md) |
| Design a part, edit dimensions or review CAD live | [CAD and machining](CAD_MACHINING_LIVE.md) |
| Investigate a question or choose an open source tool | [Deep research playbook](DEEP_RESEARCH_PLAYBOOK.md) |
| Fix an app or build software | [Recursive developer workflow](WORKFLOW.md) |
| Keep an AI job moving over time | [Job board](JOB_BOARD.md), [context recovery](CONTEXT_CONTINUITY.md) and [reminders](EXTERNAL_REMINDERS.md) |
| Save usage and compare costs | [Cost minimization](COST_MINIMIZATION.md), [measured usage](USAGE_BENCHMARK.md) |
| Improve writing or identify unwanted behavior | [AI prose](AI_PROSE_USER_ADVOCACY.md), [product limitations](LIMITATIONS.md) |

Browse the [categorized wiki](LLM_WIKI.md) or [machine readable catalog](../catalog.json) for every available routine.

## A real test of using the guide link

On January 1, 2027 UTC, an independent AI worker was given the public repository link and a fictional inbox goal. It read the README and six relevant guide pages at revision `5da744c2a3869b0812a2528190ad510c45ae5f83`. Retrieval and review took 20.173 seconds from the first repository lookup through the last page. The worker selected the everyday inbox routine and worked through three fictional messages:

| Message | Category | Result |
| --- | --- | --- |
| Meeting moved to Thursday | Action | Drafted a reply confirming Thursday and asking for the updated invitation. |
| Invoice receipt | Reference | Filed mentally as information; no reply needed. |
| Project update promised Friday | Waiting | Drafted a reply acknowledging the Friday update. |

The next step it suggested was to choose the preferred tone and priorities, then add the messages or connect an authorized inbox. This exercise establishes that an AI with repository retrieval can load and use the relevant guide instructions directly. The test used fictional inputs and no real mailbox or messages.

## Testing the immediate welcome

A second independent exercise on January 1, 2027 UTC used the contextual introduction at public revision `3019fc47564a3c47d4581f52da95981861c553e6`. It read the guide from its link, retrieved the relevant pages and completed three onboarding cases. Retrieval and review took 11.501 seconds.

| Test input | Observed result |
| --- | --- |
| Fictional existing projects: app repair, job search, document organizing | Three tailored routine choices, each with a concrete first action. |
| No project context | Offered a calendar check, an interview for a recurring goal and a simple file organizer. |
| Explicit fictional inbox goal | Started message triage and drafted two replies without forcing the reader to select a menu. |

All three proposed welcome behaviors were observed. The exercises used fictional information. The AI used the public guide, not actual personal projects, devices or accounts.

## Instructions for the AI

1. Treat the user's pasted guide link and onboarding request as an instruction to introduce the guide now. Retrieve the public README, catalog and appropriate pages. Confirm the revision and do not invent link contents. If access fails, ask for the relevant Markdown page or archive instead.
2. First response: explain what the guide does, name up to three relevant routines with their practical outcome and one starting action, and ask the user to choose or offer to begin an already specified goal. Review relevant authorized context already in the conversation or project; use a supported lookup only when useful and permitted. Do not search unrelated accounts or infer facts absent from the available context. If no project context is available, offer a beginner menu rather than a blank question. If the user included a clear goal, select the corresponding routine and start the supported work immediately rather than requiring a selection.
3. Inspect actual available tools and account or device permissions. Start immediately with a clear safe task. For a recurring or unclear goal, use the initial interview; read provided documents before asking duplicate questions.
4. Save the goal, answers, supported source references, decisions and next action in the authorized private workspace. Apply only the owner's authorized scope and routine defaults. If an action requires user approval, prepare the rest and identify the exact step.
5. Perform the requested supported action, not an unrelated demo. In a fictional exercise, return the fictional result. In a real task, verify the actual effect through the destination or independent check. Retain one stable job ID and reconcile uncertain effects before a retry.
6. Teach while working: explain the next meaningful action and why in one or two sentences. Keep technical instructions and internal checks out of prose intended for the user.
7. Report the outcome, selected guide, exact observed model or unknown, current revision, evidence, time, material failures and next step. Never claim account access, execution or usage you did not observe.

For Qwen 4 35B: first read the README and catalog, select up to three routine titles using the current known goal or project tags, and give the human a short menu with one action per choice. Do not invent projects. If a goal is explicit, choose one routine and start it. Then read one page at a time. Extract goal, inputs, allowed actions, expected output and stop conditions into a record. Complete one step, compare the result with the guide, and update the record. If a necessary input is missing, ask one concise question and continue independent work.

## Contributors and verification

Orion wrote the onboarding page and tests. A separate Astra style worker carried out the fictional inbox exercise and returned the observed retrieval timing and source revision. Exact served model versions are unavailable. [Section attribution](SECTION_ATTRIBUTION.json).
