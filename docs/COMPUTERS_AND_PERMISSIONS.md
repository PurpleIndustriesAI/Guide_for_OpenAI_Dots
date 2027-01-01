---
type: guide
title: Computers, apps and permissions
status: documentation
id: GUIDE16
category: Access
tags: [computer, plugins, auth, privacy]
---
# Computers, apps and permissions

## Choose the right surface

| Surface | Good fit | What it does not imply |
| --- | --- | --- |
| Direct Dot work | Research, coordination, supported app actions and review | Unlimited usage or access |
| Dot cloud computer | Files available there, cloud browser, portable builds | Your local files or browser login |
| Connected computer task | Local files, local tools or an actual installed app | Access while that computer is offline, or another task's state |
| Separate Work or Codex task | A development or local capability requiring that task | Direct Dot allowance treatment |
| Phone messaging | Send the Dot instructions and read its replies | Access to your other SMS, apps, or phone screen |

Use the [official computers and apps guide](https://learn.chatgpt.com/docs/dots/computers-and-apps). On the intended computer, open the Dot profile in the ChatGPT desktop app. In Computers, select Allow access for Your computer, review the confirmation, then confirm. Keep the computer online with the app open. Inspect the actual local task in its sidebar. Revoke access to remove the connection. An offline indicator is not revocation. Existing Codex or Work Sync setup is a separate permission.

Ask the Dot which computer and task is actually running. A separate thread can operate on one computer at a time. Changing the selected computer does not move an existing task or its files. For a local task, keep its original result and use the supported file transfer or connector rather than assuming identical copies.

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
