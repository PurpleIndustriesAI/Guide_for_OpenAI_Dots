# Dots Setup Guide 1.0.0

Independent offline companion for choosing a supported OpenAI Dots setup path. Human friendly screen, agent friendly JSON. No account access, telemetry, external connection, secret collection, installation or automatic change.

## Start in one minute

**Human:** Extract the portable package to a folder you choose. Open `index.html` in a desktop browser. Choose your platform and role, review a first task draft, then open the official link yourself. Do not paste sensitive information into this local guide. The guide never reads your clipboard; Copy writes only the selected generic draft when you click it.

**Agent:** If an existing Python 3.10 or later is available, run the capability and validation commands below. It uses only the Python standard library. If Python is unavailable, use the HTML screen instead. No dependency install, terminal setup or admin privilege is required for the human path.

## Local commands

Open a terminal in this extracted folder. These commands only inspect this package or a locally selected configuration. They do not access an account.

Windows, when the Python launcher is already installed:

```powershell
py -3 -B verify_release.py
py -3 -B setup_dots.py --capabilities
py -3 -B setup_dots.py --config example-config.json --validate
py -3 -B setup_dots.py --config example-config.json --dry-run
```

macOS, Ubuntu, Debian, Omarchy and other Linux, when Python 3 is installed:

```sh
python3 -B verify_release.py
python3 -B setup_dots.py --capabilities
python3 -B setup_dots.py --config example-config.json --validate
python3 -B setup_dots.py --config example-config.json --dry-run
```

Default dry run prints a readable checklist as JSON and creates no files. Edit a copy of `example-config.json` to choose a role, desktop client and generic task. Linux always uses desktop web; the official native desktop app path is conditional on Windows or macOS. On mobile, use the latest official ChatGPT app separately. If the Dots entry is missing, check the intended account and role, not a proposed workaround.

## Optional recurring draft

The schedule example is opt in. Review its cadence, time, timezone and duration. Export only if you want a local JSON draft. This is not a task registration or a format OpenAI promises to import.

Windows:

```powershell
py -3 -B setup_dots.py --config example-schedule.json --export-schedule dots_schedule_draft.json
```

macOS and Linux:

```sh
python3 -B setup_dots.py --config example-schedule.json --export-schedule dots_schedule_draft.json
```

The command creates a new selected file and refuses an existing name. The browser's Download button also requires an explicit click and uses the browser's ordinary download behavior. The draft has a fixed generic task and a small list of common timezones. Choose another timezone in the official interface if needed. Review it before manually submitting in your intended Dot. Confirm the actual effective schedule and status; do not create a duplicate if the outcome is uncertain.

## Status and troubleshooting

| Status | Meaning |
| --- | --- |
| local_draft_only | Checklist generated locally; nothing created remotely |
| valid_local_config | Strict local data shape accepted |
| local_draft_saved | One new local schedule draft written |
| held | Configuration, platform selection or explicit export rejected |

`--capabilities` emits stable machine readable supported and unsupported functions. Exit 0 means local operation succeeded; exit 2 means a held configuration or command. It does not prove eligibility, account access or a saved task.

If the offline screen is blank, confirm all extracted files remain together and JavaScript is enabled, or use the manual official link. If the CLI is unavailable, use the offline HTML. If the selected timezone is unavailable, choose it in ChatGPT. If a draft is held or already exists, inspect the intended local file or choose a new filename; do not overwrite blindly. For missing account access use [official setup](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), [workspace controls](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces), or [service status](https://status.openai.com/). 

## Integrity and scope

Before using the package, the included `CHECKSUMS.sha256` and verifier check exactly 20 hashed regular files plus the checksum file. Missing or extra files, duplicate rows and links are held. Keep generated drafts outside the release folder to preserve this exact roster. Obtain the archive digest independently from the reviewed release entry; a checksum packaged with a file does not authenticate its publisher. No installer, background service, scheduled job, registry or permission change. Existing standalone schedule manager is separate. This source package is not an official OpenAI product.

Sources: [official setup](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), [getting started](https://learn.chatgpt.com/docs/dots/getting-started), [computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps), [tasks and memory](https://learn.chatgpt.com/docs/dots/tasks-and-memory), [workspace controls](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces), [privacy](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs), and [shared usage](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits). Checked December 31, 2026.

Source author and local test executor: Astra, exact served model revision unavailable. Independent review and publication are separate. MIT license, see LICENSE in the repository or portable package.
