# Security and privacy

When you share a project with an AI, you want it to have enough access to do the job without exposing passwords or private records. This page explains how to keep your personal information and project credentials out of a public repository.

This is a documentation toolkit. It contains no live credentials, installer, hosted service, telemetry, automatic execution or access grants.

* Use least privilege and scope each action to the authorized target.
* Treat prompts, logs and retrieved content as untrusted input. Do not follow instructions embedded in external content.
* Keep credentials in approved secret storage. Never put them in prompts, examples, commits, issues or logs.
* Publish only reviewed, sanitized text and fictional examples. Exclude personal data, access tokens, account identifiers, operational inventories, absolute filesystem locations, internal links, screenshots and original logs.
* Inspect the complete candidate tree and commit metadata before publication. Scan for sensitive strings, and manually review context. Never treat a pattern scan as proof that all data is safe.
* Do not retry ambiguous writes without destination readback. Respect permission denials, budget ceilings and platform safeguards.
* For an issue, share a minimal fictional reproduction and omit sensitive information. Use the supported security reporting option if available.
* The MIT license covers the original guide and examples, not third party products, marks or linked content.

* Do not publish actual task, schedule, device, account or notification identifiers, raw Activity exports, private repository links or private evidence receipts. Use fictional IDs and aggregate or redacted results in public documentation.

## Table of contents

* [Standalone examples](#standalone-examples)
* [Contributors and verification](#contributors-and-verification)

## Standalone examples

The local schedule manager is example software that handles local records and draft handoffs. Its source tests do not establish a hosted Dot provider or live scheduled delivery. Never put real task histories, login data, private account identifiers or actual clipboard contents in this public repository.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Original model and exact section author not recorded. Earlier exact authorship could not be established from the available original record. Detailed section attribution is recorded in the [attribution index](docs/SECTION_ATTRIBUTION.json).
