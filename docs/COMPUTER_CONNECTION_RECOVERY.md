---
type: guide
title: Recover a disconnected computer
tags: [computer, connection, recovery, identity, verification, security, ui_target]
status: documentation
---
# Recover a disconnected computer

Use this routine when a Dot cannot access a previously connected computer. Preserve the existing connection and original task. This is an independent recovery checklist, not a built in OpenAI restart feature.

## Identify the failing connection

Open [Computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps) and the Dot profile. The official connection uses the ChatGPT desktop app on the intended computer. Keep the computer online and that app open. An Offline indicator describes availability to the Dot; it does not prove that the computer is powered off or that access was revoked. Cloud work and separate Work or Codex connections have different connection states.

| Observation | Conclusion | Next step |
| --- | --- | --- |
| Dot shows Offline | Dot access unavailable | Check the intended computer independently if an authorized route already exists |
| Computer answers a trusted remote check | Computer reachable by that route | Check the ChatGPT desktop app and existing account and workspace |
| App window closed | Window state changed | Check actual app exit separately; closing a window may only hide it |
| App restarted but Dot still Offline | App restart observed, Dot access not restored | Stop repeated restarts and report the exact remaining connection problem |
| Dot shows connected | Connection available | Perform a harmless read through the intended Dot task and verify the actual result |

Do not assume a similarly named device is the same one. A reachability check is not app acceptance. If neither the owner nor an existing trusted route can verify the computer, mark its actual state unknown and ask the owner to check it. Check [OpenAI status](https://status.openai.com/) if a service incident may be relevant.

## One graceful recovery attempt

1. Record the original task, expected target, current connection indicator, app identity and observed time. Use only the intended account and workspace. Keep any pending or uncertain write held until the actual destination is reconciled.
2. Confirm the computer identity through the existing authorized route or with the owner. Check the installed ChatGPT desktop app by its normal application identity, publisher and available version or process status. Do not match only a window title, a stale alias or an unrelated app.
3. Ask the owner before closing the app. Save or preserve unsaved work, check active tasks and avoid disturbing unrelated windows, games, calls or services. Before quitting, confirm that the owner is available to relaunch the app if the direct connection depends on it. Confirm an existing authorized alternative or an owner present at the computer. If safe exit or relaunch cannot be confirmed, stop and let the owner resolve it.
4. Use the application's normal Quit or Exit action where available, with the approved scope. Confirm that the intended application actually exited through ordinary app or operating system status if available. A window disappearing is not exit verification. Do not forcibly terminate processes, restart the computer or repeatedly close windows as a substitute.
5. Reopen the same installed desktop app through its normal launcher once. Verify that the intended app really started. A launcher request without a new running process is not a restart receipt. If the remote session cannot launch the app, ask the owner to open the normal Start menu on Windows or their usual application launcher on another platform. Do not invent inaccessible controls or try elevated activation, logout or an operating system restart without separate scope. Verify the intended app identity and account or workspace using its normal interface. Keep the existing connection registration. Do not remove it, create another pairing, switch accounts or copy credentials as a recovery shortcut.
6. Recheck the Dot connection for the exact computer. Use one bounded observation window, record elapsed time and the current indicator, and stop if it remains unavailable. An app restart receipt does not establish Dot reconnection.
7. If connected, use the original task or an explicitly scoped harmless read through the intended computer. Confirm its actual target, result and destination independently. Resume the original job only after that read succeeds and any previous uncertain effects are reconciled.

If the owner sees a legitimate new approval or sign in request, use the supported confirmation or private sign in interface. Do not skip a changed identity, host key or certificate warning. Do not re-pair automatically. A genuinely revoked connection must be restored by the authorized owner through the normal product flow.

## When a launcher is obscured

The owner must remain available for the normal relaunch. A taskbar item can have the expected accessible label and registered application identity while another overlay covers its clickable area. A native window at the point and the accessibility element at the point are different observations. Microsoft documents [native window identification at a point](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-windowfrompoint) and [accessibility element identification at a point](https://learn.microsoft.com/en-us/windows/win32/api/uiautomationclient/nf-uiautomationclient-iuiautomation-elementfrompoint) separately. Neither observation alone proves a click will launch the intended app.

| Observed target state | Safe decision |
| --- | --- |
| Accessible label and application identity match, but hit target is another overlay | Hold. Do not click through the overlay |
| Native hit reports the taskbar, but accessibility reports a different target or no current clickable point | Conflicting evidence. Hold and request owner help |
| Exact current physical target, visible clickable control and applicable observations agree; owner approved the action | One scoped launch attempt, then verify |
| An approved click returns without a verified new app process or running instance after the previously verified exit | Launch unverified. Hold; do not repeat |
| Actual intended app instance confirmed | Check the Dot connection separately, then perform the harmless read |

Use the supported current target observation and the actual point and binding, not a cached rectangle, guessed coordinate, label alone or stale application alias. If observations disagree or are unavailable, do not send input. If the owner explicitly authorizes normal dismissal of an unrelated visible overlay, first verify that exact overlay and the current focus. Use its ordinary dismiss control only. Do not disable its service, change its settings, expand permissions, take unrelated focus or bypass an inaccessible control. Reobserve the launcher and its target after dismissal. If a previous launch attempt is unresolved, do not use dismissal as permission to repeat it.

Fictional example: An accessible launcher label appears correct, but its hit target belongs to an unrelated overlay. Hold that click. Later, one separately approved click on a verified physical launcher target produces no verified new app process. Record that result, stop the attempt and ask the owner to open the usual Start menu themselves. A click receipt is not a launch receipt.

When the owner opens the app manually, read back the exact intended app instance, existing account and connection state. Do not report recovery until the intended computer's Dot connection and harmless read are verified.

## Independent remote access is optional

An already authorized remote access service or independent companion can help verify whether the same computer and intended app are available. It is a separate service with its own identity, permissions and documented recovery path. It is not required for the ordinary OpenAI Dots computer connection. Use only a narrow read of current availability or the explicitly approved graceful app operation. Do not install a new remote tool, bypass access controls or grant broad computer control just to fix connection status. See [Dots Access compatibility](DOTS_ACCESS.md) for the separate companion publication boundary.

If the alternative route fails, keep that result distinct from the Dot indicator. The official [Windows packaged application activation reference](https://learn.microsoft.com/en-us/windows/win32/api/shobjidl_core/nf-shobjidl_core-iapplicationactivationmanager-activateapplication) describes activation in the current session and separate success and error returns. A failed activation, such as Access Denied (0x80070005), is not launch evidence. Use the owner controlled normal launcher rather than bypassing the session boundary. Do not try unrelated host names or repeatedly run an uncertain action. Continue independent cloud work when appropriate.

## Receipt and next step

Record the original task, observed time, computer verification status, intended app identity, exit and reopen status, connection outcome, harmless read result, blocker and accountable next actor. Keep actual device identifiers, account information and diagnostic details in private records, not in a public guide or issue.

Fictional receipt: Window closed; actual app exit unverified; reopen not attempted; Dot connection unavailable. Next: owner confirms the normal full exit and reopens the same app.

Fictional alternate receipt: Full normal exit verified; launcher request made; activation denied and no new app process verified; Dot remains unavailable. Next: owner opens the usual app launcher, then the agent verifies the app and connection. Other apps are unchanged.

If you cannot verify a normal app exit, ask the owner to save their work and reopen the desktop app using its usual controls. Then check the existing connection and harmless read again. Do not claim that recovery passed without those observations.

Recovery rollback is conservative. Stop when an unauthorized, ambiguous or failed action occurs. Restore only the previously verified app state through its normal launch or documented maintainer route. Preserve unrelated apps, the original task, existing registrations and permissions. A connectivity check is not permission to install software or repeat a write.

## Sources and maintenance

Official [setup and troubleshooting](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), [computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps), and [privacy controls](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs) checked December 31, 2026. The graceful recovery order above is independent operational guidance; official pages do not certify a restart or guarantee a particular remote route. The two Windows reference pages establish different point observation interfaces, not a guarantee of successful input or launch.

Qwen 4 35B: preserve the distinction between the host, client, Dot connection and task result. Record actual observed stages; keep unknowns unknown. Check public source links and all guide tests before editing this checklist. Never publish private operational receipts. Author: Astra, OpenAI assistant, exact served revision unavailable. This guide records no live product test.
