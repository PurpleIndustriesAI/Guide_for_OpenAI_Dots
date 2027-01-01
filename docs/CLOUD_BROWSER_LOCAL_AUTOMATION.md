# Dot cloud browser and local desktop automation

Your Dot can sometimes open a website on its own cloud computer or use an app you connected. It can also work on your actual desktop when you connect it. These are different places with different sign ins, files and capabilities. Start by choosing the one that already has what your task needs.

Topic GUIDE34. Source author: Astra, exact served model revision unavailable. Official references checked January 1, 2027 UTC. This guide helps you choose where the AI works and how to check its result.

## Table of contents

* [Which route should I use?](#which-route-should-i-use)
* [Website sign in without exposing credentials](#website-sign-in-without-exposing-credentials)
* [Store important information securely](#store-important-information-securely)
* [Named workflow: website to desktop](#named-workflow-website-to-desktop)
* [Evidence and limits](#evidence-and-limits)
* [Contributors and verification](#contributors-and-verification)

## Which route should I use?

| Route | Appropriate use | Important boundary |
| --- | --- | --- |
| Connected app or plugin | Supported record search, read or explicitly authorized update | Scope and connected account must match |
| Dot cloud computer and browser | Research, documents, software work and supported website tasks while your computer is off | Separate computer, files and browser sessions |
| Separate Codex cloud task | Isolated source work with an approved repo and prepared environment | Different workspace and usage attribution |
| Connected local computer | Installed apps, local files, relevant existing browser, hardware and native acceptance | Device must be online and app open; local access is separately granted |
| Owner takeover | Unsupported automation, verification or sensitive final action | Owner uses the actual visible intended interface |

The cloud computer is a separate managed environment, not the user's Windows desktop. Check its available software, OS and capabilities instead of assuming Windows app compatibility or Linux tool availability. The cloud browser does not inherit normal local browser tabs, cookies, extensions, saved credentials, or existing sessions. Cloud work may persist across tasks; separate agent work does not imply every browser tab is a separate credential vault.

Open the Dot profile and inspect Computers, then open the cloud computer if offered. For manual work, use Take over and Return control. Opening a computer preview alone does not transfer control.

To connect a local device, open the Dot profile in the ChatGPT desktop app on that computer, select Allow under Computers and confirm Allow access. Repeat for another device. Keep it online and the ChatGPT app open. Revoke access when appropriate. Codex connection and Work Sync do not automatically grant the Dot local access. Phone messages can coordinate either route but are not a desktop connection.

## Website sign in without exposing credentials

When a supported site requests authentication, check the exact address and intended account. Use the protected sign in form or normal website takeover and complete required verification. The protected form sends the credential directly to the remote browser outside the conversation. Never paste passwords, codes, account tokens or cookies into chat, logs, source, Git, screenshots or another agent's prompt.

ChatGPT Passwords, when offered, can save a login for future use. Saving is optional. Confirm the specific saved login when asked to use it again. A currently valid session is different from a saved password; verify which account is active without exposing private details.

1Password is a separate optional integration. Current documentation covers eligible Plus, Pro and Business workspaces with individual or family accounts hosted on 1password.com and Personal or Private vaults. It fills an approved login rather than granting access to the full vault. Shared vaults, Teams and Business 1Password accounts are unsupported by this route; the documented integration does not create or update entries and does not handle passkeys or federated login through providers such as Google or Facebook. Use the normal owner verification route instead.

When offered, connect through Settings > Passwords or the relevant Credential Manager in Settings > Cloud browser. Select the exact saved login and approve it for the verified website. Disconnect the manager through the applicable Settings screen if needed. Cookies and saved credentials have separate revocation behavior. The website decides session duration, so future automation can require authentication again.

Read [cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt), [computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps), [privacy and security](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs) and [workspace settings](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces).

## Store important information securely

You can make autonomy easier by saving the facts and preferences your Dot needs for a particular goal. A private profile can hold your approved answers, relevant document references, dates and decisions.

Keep actual identity documents and other sensitive files in an authorized private document store or protected local folder. Use the normal secure sign in flow or a password manager for passwords, and Wallet for supported card payments. A private GitHub repository can hold versioned project instructions and appropriate private metadata; it is not a password vault.

For an ongoing project, have the Dot retrieve the relevant profile first and update it when you correct a fact. Give it access to the specific files it needs rather than sharing everything. Use a separate profile for each person or project. Review the destination before sending any document to another party.

## Named workflow: website to desktop

Human prompt: "Read the currently shown public status on the authorized site. Use the connected app if it supports the exact read, otherwise cloud browser. If the site blocks the browser, tell me what was observed and try my connected desktop only if the supported route is available. No account changes or submissions. Return source, date, route and exact observed result."

AI operator sequence for Qwen 4 35B or another qualified worker:

1. Resolve the exact site, scope and target account when applicable. Check plugin availability and supported action.
2. Use the narrowest actual read path. Record route, start time, observed result and any error category.
3. When authentication is needed, request the protected sign in or owner takeover. Do not extract or move credentials.
4. If cloud access fails, preserve the observed error and consider a distinct supported local route with the device and permission already verified. A local task may be separate and does not inherit the cloud session. Do not bypass site controls or assume all browsers work.
5. Before a consequential action, reconcile target identity, permission and actual owner scope. Verify result using the intended interface; never repeat a possibly completed action merely because a response was lost.
6. Return a sanitized receipt with route, target type, elapsed time, expected result, actual outcome and next action. If a required owner step remains, name it once.

For engineering, move source research and tests to a safe cloud workspace where possible; test installed app behavior and hardware through the intended local device when necessary. A source test and native acceptance are different. Separate tasks and model costs according to the [usage guide](USAGE_BENCHMARK.md); do not claim a fixed saving from cloud, local or direct Dot work.

## Evidence and limits

Official documentation explicitly describes cloud websites that can block access or demand additional verification. An actual published guide benchmark verified direct computation and a separate native task with different timing boundaries; it did not measure comparative website completion or sign in success. This documentation adds no website speed figures or cross browser success rate. No live account authentication, browser session transfer or device setup was performed for this source update.

See [getting started](GETTING_STARTED.md), [computers and permissions](COMPUTERS_AND_PERMISSIONS.md), [limitations](LIMITATIONS.md), [troubleshooting](TROUBLESHOOTING.md) and [workflow](WORKFLOW.md).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
