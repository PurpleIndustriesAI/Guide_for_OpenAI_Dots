---
type: guide
title: Dots Access compatibility and updates
tags: [access, compatibility, release, distribution, verification]
status: documentation
---
# Dots Access compatibility and updates

Dots Access is an independent companion concept documented here, separate from OpenAI Dots and the standalone local schedule manager. This page is a public compatibility checkpoint, not an installer, hosted connector or endorsement by OpenAI. No verified public Dots Access release or owner approved public package distribution route is listed at this check on December 31, 2026.

Read the [public compatibility record](dots_access_compatibility.json) for the current publication state. An empty compatibility list means no public combination has been verified. It does not mean any particular installed copy is compatible or incompatible. A source test or an acceptance result from a separate installation cannot establish a public release.

## Table of contents

* [Start with supported OpenAI Dots access](#start-with-supported-openai-dots-access)
* [Before publishing any companion release](#before-publishing-any-companion-release)
* [Update and verify](#update-and-verify)
* [What is public today](#what-is-public-today)
* [Qwen 4 35B maintenance guide](#qwen-4-35b-maintenance-guide)
* [Contributors and verification](#contributors-and-verification)

## Start with supported OpenAI Dots access

1. Follow [Getting started with your Dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) on your eligible account. No third party companion is required for this normal connection.
2. For a local computer, follow [Computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps) in the desktop app. Review the actual computer access request and keep the selected computer available for the intended task.
3. Review app connections and action permissions in the supported interface. Account access, local device permission and action approval are distinct. See the [privacy and controls FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs).
4. Ask for a harmless read of the intended resource and confirm the actual result and source. A connection badge, saved login or an available tool description is not proof of execution.

Existing authorized installations should use their maintainer's documented distribution and recovery instructions. Where no verified public download is listed, leave the current installation unchanged and ask the maintainer for the appropriate release information. Do not install an unknown package, replace the provider, remove an existing registration or copy credentials to make a status check pass.

## Before publishing any companion release

Use a dedicated release record containing the public product version, publication date and supported operating system and architecture. If an app requires a host or companion runtime, document the exact compatible versions and minimum supported protocol. Record whether the target was actually tested, the check and acceptance results, known limitations, and the rollback procedure. Unknown values remain unknown. Do not copy a private build label, repository reference, test host, device identifier, private log or secret into this guide.

Publish only packages that the maintainer has explicitly approved for public distribution. Use the actual approved HTTPS release location and a byte count and SHA256 of the exact released package. Include expected signing identity and platform signature verification instructions where applicable. A checksum checks the selected bytes; signer verification and trusted distribution establish different properties. A valid hash alone does not authorize execution. If the exact package, provenance, dependency versions, verification instructions or required rollback are absent, keep the public package record empty. A source revision is not a package version or a signature.

## Update and verify

When a public package becomes available, compare the exact current and intended versions, operating system, architecture, host dependency and protocol against the public compatibility record. Review release notes and known limitations. Keep a verified existing package and supported recovery procedure before making changes. Check for pending work and settle uncertain effects before an update. Follow the documented installer or update action within the user's scope; do not use generic shell commands, undocumented endpoints, or a browser as a substitute for a missing protected capability.

After updating, independently read the actual installed version and loaded runtime version where supported. Verify the expected connection, permission state and one harmless scoped operation. A staged package, checksum match or installer exit code is not end to end acceptance. If verification fails, preserve the original evidence, stop new effects, and follow the documented recovery procedure. Do not automatically retry or deregister an uncertain connection. Keep account and device specific receipts in protected local records.

## What is public today

The [standalone local schedule manager](../apps/local_schedule_manager/README.md) is public example source with deterministic local scheduling and manual draft preparation. Its source tests and [Windows fixture acceptance](../apps/local_schedule_manager/WINDOWS_ACCEPTANCE.md) are separate evidence. It is not Dots Access, a hosted scheduling connection, or a public companion installer.

Maintainers should review the compatibility record whenever a public release is approved, when a dependency changes, or when native acceptance materially changes. Keep the existing public record if new release evidence is incomplete. No background install, configuration change, registration or external task is performed by this guide.

## Qwen 4 35B maintenance guide

Read the public compatibility record and the exact approved public release evidence. Keep unknown release, version, platform and signature values empty until verified. Never derive public artifacts from private source or a device receipt without explicit publication approval and a separate privacy review. Run the guide tests, review all external links against current official documentation, and distinguish actual native acceptance from a source test. Do not create an installer, registration, automatic update or access grant from this document. Source author: Astra, exact served model revision unavailable.

## Contributors and verification

Opening and latest wording: Original model and exact section author not recorded. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
