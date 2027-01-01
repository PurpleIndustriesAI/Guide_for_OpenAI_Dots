---
type: guide
title: Computers, apps and permissions
status: documentation
id: GUIDE16
category: Access
tags: [computer, plugins, auth, privacy, desktop_app, website, mobile, device_acceptance]
---
# Computers, apps and permissions

If you want your Dot to look something up, it may be able to work in the cloud without touching your laptop. If you want it to install an app or test a window on your computer, connect that actual computer. The table below helps you choose the right place to do the work, before worrying about tools or model names.

## Table of contents

* [Choose the right surface](#choose-the-right-surface)
* [Connect GitHub and verify the chosen repository](#connect-github-and-verify-the-chosen-repository)
* [Sign in to a website](#sign-in-to-a-website)
* [Scope before approval](#scope-before-approval)
* [Contributors and verification](#contributors-and-verification)

## Choose the right surface

| Where the AI works | What you can do | What it does not give you |
| --- | --- | --- |
| Direct Dot work | Research, coordination, supported app actions and review | Unlimited usage or access |
| Dot cloud computer | Research, documents and code on a separate computer | Your own computer files or browser login |
| Connected computer task | Open your files, use programs and test apps on your own computer | Access when that computer is offline |
| Separate Work or Codex task | Create or edit files, write code and test apps | The same usage rules as direct Dot work |
| Phone messaging | Send the Dot instructions and read its replies | Access to your other SMS, apps, or phone screen |
| Desktop website | Initial setup, chat and eligible cloud work | Connection to your computer merely from opening the website |
| Current ChatGPT desktop app on Windows or macOS | Connect the intended computer, then use supported local tasks | Automatic permission for another device or privileged action |
| ChatGPT Android or iOS app | Coordinate, review and use supported cloud or connected computer tasks | Phone screen or arbitrary mobile app control |

Use the [official computers and apps guide](https://learn.chatgpt.com/docs/dots/computers-and-apps). On the intended computer, install the current [official ChatGPT desktop app](https://chatgpt.com/download/), sign in to the intended account and workspace and open the Dot profile. In Computers, identify this target, select Allow, review the confirmation and confirm Allow access. Keep the computer online with the app open. Inspect the actual local task in its sidebar. Revoke access to remove the connection. An offline indicator is not revocation. Existing Codex or Work Sync setup is a separate permission.

Ask the Dot which computer and task is actually running. A separate thread can operate on one computer at a time. Changing the selected computer does not move an existing task or its files. For a local task, keep its original result and use the supported file transfer or connector rather than assuming identical copies.

### First check that the AI can read your computer

Create a disposable folder with one known harmless text file yourself. Specify only that folder, the target computer and the expected content to the Dot. Ask it to identify its actual computer, list the folder and return the file content or digest. Compare independently, including the named target and task route. If the cloud computer was selected instead, change the appropriate local task selection rather than copying private files into cloud as a workaround.

Opening the desktop client, installing GitHub CLI or connecting GitHub does not itself grant local computer access. A successful harmless read does not grant permission to install software, use elevated access or change device configuration. For an ordinary website task the connected app or cloud browser may already be sufficient. Cloud browser sessions and local sessions are distinct.

For step by step examples of enabling Computer Use and changing settings, start with the [beginner guide](BEGINNER_QUICK_START.md).

## Connect GitHub and verify the chosen repository

1. Open ChatGPT Settings and Plugins, then select GitHub or an available plugin containing GitHub. Follow GitHub authorization for the intended account or organization.
2. Select only the repositories needed. Installation and repository permissions are distinct. Organization administrators may need to approve either.
3. Ask for a harmless check of the selected repository, branch and known file. Verify the actual source and revision.
4. If repositories are missing, check the selected account and installation permissions before reconnecting. Access can take several minutes to appear. The standard GitHub app retrieves authorized content on demand, rather than maintaining a synchronized GitHub index.
5. The standard GitHub app documented for ChatGPT reads repositories. For a write, select an explicitly available and authorized write capability, such as Codex with a verified checkout. Review the destination and branch before a change. Do not treat read permission as write permission.

Official [GitHub connection instructions](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) and [app permissions](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt).

## Sign in to a website

Cloud sign in is separate from a local browser session. If a supported private login form is offered, verify the website and enter credentials there. If the site requires you to take control, use the offered browser handoff and return control after signing in. A saved login and an active session are not the same. Reusing a saved login requires the supported confirmation.

Do not send passwords or verification codes in ordinary chat, store them in scripts, or copy browser profile databases. A service may block cloud browsers; try a supported connected computer route if available, not methods to bypass site protection. Follow the [cloud browser guide](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt).

## Scope before approval

Plugins, workspace settings, local device permissions and service authorization are separate controls. Review the requested action and destination. A saved instruction can narrow permitted behavior or express standing approval for supported actions within the scope you specify; it does not add app access, defeat platform checks or remove required human actions.

Use the [privacy FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs) and [workspace controls](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces). In a managed workspace, ask the administrator about the exact blocked capability without asking them to remove unrelated controls.

Phone texting is a limited beta for eligible Pro accounts in the United States, Canada and Mexico using iMessage or RCS. It is not ordinary SMS or group messaging; enabling it does not grant access to other text conversations. Texting transport uses a service provider and is not end to end encrypted between you and the Dot. Use the [official setup guide](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) to check personal availability. Do not treat a messaging connection as device control.

Next: [security](../SECURITY.md), [troubleshooting](TROUBLESHOOTING.md).

For the separate independent companion, read [Dots Access compatibility](DOTS_ACCESS.md). The normal OpenAI Dots computer connection does not require it.

See [manual approval and autonomous work](AUTONOMY_AND_APPROVALS.md) for the difference between asking for task permission, app access, required confirmation and an unwanted restriction.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Section specific contributions: Choose the right surface (Astra source worker; exact served model unavailable; later Orion, OpenAI assistant; exact served model unavailable wording).
