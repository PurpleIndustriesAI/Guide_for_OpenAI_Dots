---
type: guide
title: Start with ChatGPT, Dots and Codex
id: GUIDE38
tags: [beginner, desktop, computer_use, codex, automation, email, discord, simple_english, guided_help]
status: documented_workflow
---
# Start with ChatGPT, Dots and Codex

You do not need to know how to program to use these tools. Start with a task you do often. You can ask for help with a document, a spreadsheet, a website or a small app. Once the basic task works, ask the AI to improve it.

You can ask the AI to help with every step below, including choosing a tool, installing the desktop app, explaining a permission, or fixing an error. Ask it to show you one step at a time and wait until you understand before moving on. If you are not sure how to begin, use [this setup prompt](GETTING_STARTED.md#ask-the-ai-to-guide-you).

## Table of contents

* [Which tool do I use?](#which-tool-do-i-use)
* [Connect your computer to your Dot](#connect-your-computer-to-your-dot)
* [Enable Computer Use on the desktop](#enable-computer-use-on-the-desktop)
* [Adjust how your Dot works](#adjust-how-your-dot-works)
* [Try these useful Codex projects](#try-these-useful-codex-projects)
* [Ask the Dot to manage the improvement loop](#ask-the-dot-to-manage-the-improvement-loop)
* [Words you may see later in the guide](#words-you-may-see-later-in-the-guide)
* [For the AI helping a beginner](#for-the-ai-helping-a-beginner)
* [Contributors and verification](#contributors-and-verification)

## Which tool do I use?

| Tool | What it means | Example |
| --- | --- | --- |
| ChatGPT Chat | Ask a question or have a conversation. | Explain a bill or draft a message. |
| Dot | Give the AI a goal to manage over time. | Check a job list, remind you and follow up. |
| Codex | Ask an AI to work on files, write code, build a program or fix one. | Edit a report, create a simple app or repair an existing program. |
| Computer Use | Let the AI see and interact with an app on a computer. | Open Calculator, use a website or test a button. |
| Cloud computer | A separate computer where eligible AI tasks can run. | Research, write code or prepare a document while your PC is off. |

You can use ChatGPT Chat and your Dot from a desktop website or app. The website alone cannot control the screen, apps or files on the computer you are using. To let the AI use apps on that computer, install the ChatGPT desktop app and enable the relevant access. You can also message the same Dot from the website or phone while it works on a different computer that you already connected.

Codex can work on a connected desktop or a separate cloud computer. The desktop app is the practical starting point for programming, editing and testing software on your own computer. Eligible Codex Cloud tasks can also write and test code from a browser without touching your PC. See [Codex environments](https://learn.chatgpt.com/docs/environments/modes) and [cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments).

## Connect your computer to your Dot

1. Download the [ChatGPT desktop app](https://chatgpt.com/download/) on Windows or macOS. Open it and sign in to the account you use for your Dot.
2. Open your Dot and its profile. Find Computers. Select the computer you are using, then select Allow. Review the request and confirm Allow access.
3. Keep the desktop app running and the computer online. On your phone or in a browser, you can now ask the same Dot to work on that connected computer when the needed permissions and tools are available.
4. Ask the Dot to identify the connected computer. Give it a small text file in a new test folder. Compare its answer with the file yourself.
5. To remove access later, open the computer connection and select Revoke access.

See the [official Dot connection steps](https://learn.chatgpt.com/docs/dots/computers-and-apps). Menu wording can vary by release. A Dot computer connection is distinct from a Codex connection and Work Sync.

## Enable Computer Use on the desktop

Computer Use is the ability to see an app window and use its controls, such as buttons and text boxes. A file read or a chat response alone does not show that the AI can use an app.

1. Open a chat in the desktop app. Select an available thinking effort above Instant, or start in Codex.
2. Open Settings and find Computer use. Under Control, find Any App. Select Install if needed, or activate the switch. If your app has a Computer Use plugin screen, follow its setup.
3. Review and allow the specific app when prompted. On macOS, allow the requested Screen Recording and Accessibility permissions if you want that access. On Windows, keep the target app visible on the active desktop.
4. Try: “Open Calculator with Computer Use. Enter 17 plus 25. Show me the result.” Compare the actual screen with 42.
5. You can stop the task or revoke saved app access in Settings under Computer use. On Windows the AI can move the mouse and type on the active desktop, so avoid using the same desktop at the same time.

See [official Computer Use setup](https://learn.chatgpt.com/docs/computer-use). If Any App is missing, check available individual app controls and workspace eligibility. A website or phone can send instructions to an already connected computer, but does not add access by itself.

## Adjust how your Dot works

Open the Dot profile or sidebar. On mobile, Customize may contain Behavior and Plugins. Use Behavior to enter your writing or task preferences when available. Use Plugins to connect apps such as email or GitHub. Device connections live under Computers in the profile.

For action approvals on desktop or web, check Settings, Personalization, Permissions and Custom rules. On mobile, check Customize and Custom rules where available. These settings change how the Dot handles the actions you describe. App and computer access still need their own permissions. See [Dot controls](https://learn.chatgpt.com/docs/dots/controls).

Read [manual approval and autonomous work](AUTONOMY_AND_APPROVALS.md) to decide which actions you want to review and which routine tasks can run independently.

## Try these useful Codex projects

Open the desktop app, select Codex, choose a folder for your project and choose This computer for local work. For cloud work, select Cloud and the appropriate environment if available. Describe the job in normal English. Ask for a small working example before expanding it.

### Edit your documents

> Use the example documents in this folder. Make a consistent report template, correct the formatting and save a separate finished copy. Open the result so I can check it.

You should receive an actual new document, not just instructions. Check the file and layout before replacing any original.

### Create a simple program

> Build a small program that organizes the fictional files in this test folder by file type. Show a preview. Run it on sample files, then show me what changed.

Start in a test folder. Once the program passes the test, choose whether to use it on your files.

### Make an automatic email reply program

> Build a program that detects new messages in a test inbox, chooses a reply from my approved template, and creates a draft. Test with sample messages, including duplicates and unexpected senders. Show me the exact result.

When the draft mode works, you can decide whether to enable automatic replies for a defined inbox, sender group and message type. Use an actual supported email event or polling interface. Ensure a single incoming message gets one reply, prevent reply loops, record the result and provide a stop button. No real email is sent by this guide.

### Relay selected Discord messages to email

> Build an app that listens to a selected test Discord channel and prepares an email with the message text and link. Use fictional messages. Test duplicates, missing permission and a stopped connection.

Use an approved Discord integration and the person's approved email destination. Do not relay unrelated channels or private messages. The first actual delivery requires a verified sender, recipient and authorized scope. A local test does not prove that a real provider received the message.

## Ask the Dot to manage the improvement loop

After the first program works, have the Dot keep checking it. It can test the app with Computer Use, ask Codex to inspect the code, give the findings to the Astra swarm, check the GitHub patch, hand installation back to Codex and test the same app again. See [the illustrated workflow](WORKFLOW.md) and [reminders](EXTERNAL_REMINDERS.md).

Start with one task. Check the result, then give the AI useful feedback. When you ask it to do a job repeatedly, use a [job list](JOB_BOARD.md) so it remembers where it stopped.

## Words you may see later in the guide

| Technical term | What it means in everyday language |
| --- | --- |
| Source code | The files that contain a program's instructions. |
| Patch | A change to those files to fix or improve the program. |
| GitHub repository | A folder of project files and their saved change history. |
| Test battery | A list of checks that you run before and after a change. |
| Regression | Something that used to work and now fails after a change. |
| Native acceptance | Test the installed app on the actual computer. |
| Receipt | A record that shows an action happened and what result it produced. |
| Harness | The instructions, tools and checks that help an AI do a job. |

## For the AI helping a beginner

Use simple words and explain a new tool before asking the person to use it. Show the exact available app menu, not a guessed label. Give one step at a time, the expected result and what to do if the result is different. Use a fictional test before any real email, file move or recurring action. Keep the actual permissions, version, device, model and test result in the job record. Before access is available, give the person instructions they can follow themselves. Explain an approval in plain language and let the person decide.

Sources checked January 1, 2027 UTC. Features depend on plan, region, workspace and current app version. Current plan prices and measured usage are in the [cost guide](COST_MINIMIZATION.md). No real app installation, email or Discord relay was performed for this instructional example. Source writer: Orion, OpenAI assistant, exact served model unavailable.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Orion, OpenAI assistant; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
