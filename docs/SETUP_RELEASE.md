---
type: guide
title: Offline setup companion
status: published_offline_release
id: GUIDE21
category: Getting started
tags: [offline, setup, cross_platform, human, agent, release]
---
# Offline setup companion

The independent [Dots Setup Guide app](../apps/dots_setup_guide/README.md) helps a person or an agent prepare a supported setup and first task. It is a local guide, not OpenAI software, a Dot installer, or a way to provision an account.

## Table of contents

* [One minute human path](#one-minute-human-path)
* [Agent path](#agent-path)
* [Platform and account scope](#platform-and-account-scope)
* [Material limitations](#material-limitations)
* [Published offline release](#published-offline-release)
* [Test evidence](#test-evidence)
* [Contributors and verification](#contributors-and-verification)

## One minute human path

1. Obtain the published portable package linked below, verify its SHA256, extract it to a folder you choose and open its `index.html` in a desktop browser. No installation or account credentials are required by the guide.
2. Pick your computer, role and first task. Review the checklist and copy the generic first task draft.
3. Open [Dots](https://chatgpt.com/dots) yourself. Check the intended account and workspace, follow the official prompts if available, and paste the draft after reviewing it.
4. Check the actual task in Activity and verify the result. If you want recurring work, review the optional draft and confirm the actual saved cadence, timezone, destination and end condition.

## Agent path

Read the [local planner commands](../apps/dots_setup_guide/README.md). The machine readable capability manifest and strict local configuration support deterministic validation, a dry run with no writes, and optional explicit local JSON schedule draft export. The planner does not request secrets, install software, access ChatGPT, alter settings, connect apps or save a schedule. An agent must use the supported official interface and obtain the owner's applicable authorization separately.

## Platform and account scope

Windows and macOS can use the official desktop app if installed and eligible, or a desktop browser. Ubuntu, Debian, Omarchy and other Linux distributions use the desktop browser path. The guide itself is static local HTML with an optional Python standard library tool; there is no claim of a native Linux ChatGPT or Dot application. On iOS and Android, use the latest official ChatGPT app; mobile web is not supported for Dots. See the [official setup instructions](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot).

A personal account, managed workspace member and administrator have different access decisions. Do not change unrelated roles or permissions to solve a missing feature. Actual eligibility depends on the account, plan, region, workspace and rollout. A separate official app connection or computer access has its own permissions, and is not implied by setup. See [workspace controls](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces) and [computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps).

## Material limitations

The companion only prepares local drafts. For any additional supported app or product behavior, keep material limitations as visible, searchable records and verify actual acceptance. See the general [limitations policy](LIMITATIONS.md). This documentation does not change the released offline planner or its integrity roster.

## Published offline release

The [public release v1.0.0](https://github.com/PurpleIndustriesAI/Guide_for_OpenAI_Dots/releases/tag/v1.0.0) is published at commit 7722ed96a6159cfe5dcfb7f4b6b8e1b307150c0a. The portable archive Dots_Setup_Guide_1.0.0_Portable.zip is 24217 bytes with SHA256 86a09915d08a7956b25ea61f19c18d553a5eef91ade50adda883611c9cecd587. The separate SHA256SUMS.txt is 102 bytes with SHA256 010cf271e5a51cd3ac544e28efea7307bcb130a7c4e61261a0ba5783ddf4353e. Both asset byte counts and hashes were independently verified. This is a released offline planner, not an official installer or hosted integration.

## Test evidence

The exact 21 member integrity roster includes all browser runtime and tests. Check against the independently supplied archive digest before extracting; save generated drafts outside the release folder.

Version 1.0.0 has a published portable release. These measurements were collected during source and fixture review. Local Linux Python validation and Node parity passed. Windows Python and Node tests passed except one unavailable symlink creation fixture; no permissions changed. A separate signed Brave offline browser fixture verified 320, 390, 1080 and 1920 pixel widths, platform and role selection, local JSON draft download and clear, zero horizontal overflow, zero external page requests and zero page errors. Observed render durations were 182, 121, 133 and 118 milliseconds respectively in one run. These are local guide measurements, not account or service performance. The Linux cloud browser was unavailable; actual macOS, Ubuntu, Debian and Omarchy browser runs remain unverified. Actual account setup and saved schedule remain separate evidence. No quota bypass, automatic signup, payment, credential collection or unauthorized settings change. Official references checked December 31, 2026. Review [the source register](SOURCES.md) and [security guidance](../SECURITY.md).

## Contributors and verification

Opening and latest wording: Original model and exact section author not recorded. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
