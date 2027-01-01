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

## Start in a minute

1. Open a conversation with your Dot or other AI that can read a public web link.
2. Paste the following prompt and add your goal.

> Read https://github.com/PurpleIndustriesAI/Guide_for_OpenAI_Dots and use the instructions for my goal. Read the relevant pages before acting. Ask me any questions you genuinely need answered, then help me work through the task and explain how it works. Keep the job and useful decisions organized.

3. Ask it to tell you which routine it found. If the chat cannot read the repository, attach the relevant Markdown pages or the repository archive instead.
4. Connect any apps or computer that the task actually needs. For a complex task, start with the initial interview. For a simple question, begin immediately.

For example, ask "Help me organize my inbox and draft replies without sending anything." The AI can read the inbox guide, help you decide which messages need action and prepare draft replies.

## Pick a routine

| What you want | Page to use |
| --- | --- |
| Set up an AI assistant or connect your computer | [Beginner quick start](BEGINNER_QUICK_START.md) |
| Let the Dot manage any ongoing goal | [Interview and autonomy](AUTONOMY_AND_APPROVALS.md) |
| Sort email, documents, meetings and reminders | [Everyday workflows](EVERYDAY_WORKFLOWS.md) |
| Find work and prepare applications | [Job search and career intake](AUTONOMOUS_JOB_APPLICATIONS.md) |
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

## Instructions for the AI

1. Confirm the public repository and current revision. Read the README, catalog and relevant guide pages, not merely the repository description. Use the page links or ZIP the reader supplied. If a link cannot be opened, ask for that one missing file.
2. Interpret the owner's current goal and use the closest routine from the catalog. Tell the reader the selected routine in simple language. If the goal spans several routines, choose the smallest useful first step and explain the sequence.
3. Inspect actual available tools and account or device permissions. Start immediately with a clear safe task. For a recurring or unclear goal, use the initial interview; read provided documents before asking duplicate questions.
4. Save the goal, answers, supported source references, decisions and next action in the authorized private workspace. Apply only the owner's authorized scope and routine defaults. If an action requires user approval, prepare the rest and identify the exact step.
5. Perform the requested supported action, not an unrelated demo. In a fictional exercise, return the fictional result. In a real task, verify the actual effect through the destination or independent check. Retain one stable job ID and reconcile uncertain effects before a retry.
6. Teach while working: explain the next meaningful action and why in one or two sentences. Keep technical instructions and internal checks out of prose intended for the user.
7. Report the outcome, selected guide, exact observed model or unknown, current revision, evidence, time, material failures and next step. Never claim account access, execution or usage you did not observe.

For Qwen 4 35B: read one page at a time. Extract goal, inputs, allowed actions, expected output and stop conditions into a record. Complete one step, compare the result with the guide, and update the record. If a necessary input is missing, ask one concise question and continue independent work.

## Contributors and verification

Orion wrote the onboarding page and tests. A separate Astra style worker carried out the fictional inbox exercise and returned the observed retrieval timing and source revision. Exact served model versions are unavailable. [Section attribution](SECTION_ATTRIBUTION.json).
