---
type: guide
title: Central verified private profile
tags: [profile, private_records, provenance, verification, conflict, privacy, Qwen4]
status: documentation
---
# Central verified private profile

If your Dot keeps asking you for information you already gave it, a private profile can help. Keep important facts and source documents in one place, then let the Dot use the relevant confirmed information for a new job rather than asking you to repeat it. You decide what is stored and where it can be used.

This is a generic documentation pattern, not a service that collects or synchronizes personal information.

## Table of contents

* [Keep one private source of truth](#keep-one-private-source-of-truth)
* [Field level evidence and timestamps](#field-level-evidence-and-timestamps)
* [Use the profile narrowly before work](#use-the-profile-narrowly-before-work)
* [Fictional example and audit practice](#fictional-example-and-audit-practice)
* [Qwen 4 35B implementation guidance](#qwen-4-35b-implementation-guidance)
* [Contributors and verification](#contributors-and-verification)

## Keep one private source of truth

Use a user controlled local document store for essential verified profile facts, evidence references, preferences and dated corrections. Protect it with the operating system's ordinary access controls, appropriate encryption at rest, a verified backup routine and normal recovery. An encrypted store does not automatically authorize every reader. Scope access to the owner and explicitly approved readers, with revocation. Do not put the actual profile, identity documents, contact details, family information, employment records, credentials, personal correspondence or private evidence links into public or technical source repositories. This applies even to a private technical repository: a private repository is not an encrypted personal document vault. If the owner approves a separate private record system, retain only the minimum metadata appropriate to that audience and purpose.

Do not store passwords, access tokens, recovery codes, account keys or session material in a profile. Use an approved credential vault or a supported sign in interface and scoped references when necessary. Never expose secrets in prompts, logs, screenshots, example data, version control, telemetry or receipts. Keep the profile and technical documentation separate; publish only generic fictional examples.

## Field level evidence and timestamps

Give every fact a stable ID, category, state, value only when appropriate, precise evidence reference, observation timestamp and update timestamp. Use a source class that distinguishes an owner statement from a separately observed document or authorized provider result. Mark verified only against the exact claim and source: an owner confirmed preference is evidence of that preference, not independent proof of unrelated facts. A remembered answer, inference, old draft or model generated summary does not establish a fact. Keep original private evidence in its protected location and reference it from the local profile without exporting it.

| State | Interpretation and action |
| --- | --- |
| Verified | Exact compatible evidence was inspected, and the fact was observed or explicitly confirmed by the owner within its scope. Record the source, date and next review requirement. |
| Pending | A plausible detail or personal account needs the relevant additional source. Keep only what is necessary; do not promote it merely because it appears repeatedly. |
| Conflicted | Two relevant sources disagree. Preserve both private references and dates, state the unresolved difference, and hold uses that depend on a single answer. |
| Superseded | A newer applicable verified correction explicitly replaces an older fact. Preserve the prior record only for a legitimate retention need and link the new stable record. |

Do not overwrite conflicting values with the most recent chat message or merge two records because names appear similar. Compare exact subject, scope, relevant date, source authenticity and authority. A later owner instruction may change a preference or permission, but it cannot by itself prove an external event. When an apparent conflict cannot be resolved, ask for the specific missing source rather than asking for broad access. The review process must not invent facts, assume continued permission or transfer private evidence to another system.

## Use the profile narrowly before work

Before the first question, use the [memory first intake checklist](MEMORY_FIRST_INTAKE.md) to distinguish a known applicable field from a genuine missing fact or a separate action confirmation.

1. Identify the task, specific field needed and permitted audience. Retrieve only the minimum relevant record from the authoritative private store.
2. Check its state, precise evidence date, latest applicable correction, and whether the current task needs a fresh observation. If access is unavailable or a known fact is stale, report the specific gap and continue unrelated authorized work.
3. Use the value only when its evidence supports the intended claim. If conflicts matter, retrieve the original sources through the ordinary supported route and resolve or hold. Do not use guessing to fill fields.
4. Record a minimal private receipt: field ID, evidence reference, checked time, current state and the accountable action. Do not duplicate the profile in a chat transcript or technical log. Apply the owner's actual correction through the supported private record route, then verify it by reading the changed record back.
5. Keep public deliverables free of sensitive values and private references. If a user asks to share their actual profile or evidence externally, check the audience, purpose and scope first. A local verified fact does not grant permission to transmit it.

## Fictional example and audit practice

[Machine readable fictional profile](verified_profile.example.json) demonstrates field IDs, exact dates, pending and conflict custody using invented configuration preferences only. It contains no actual person's information or credential values. The offline test validates the fixture's state and evidence structure; it does not verify any real person, entitlement, account or profile.

Before publishing a guide, scan every tracked source file in the exact proposed revision, including examples, tests, generated text and documentation. Check secrets, personal identifiers, private repository and artifact references, local paths, network addresses, suspicious assignments and URLs. Record the scope, file count, revision and tool coverage; review apparent findings in place without repeating sensitive values. Keep the report private if it includes a real finding. An empty scan does not certify history, binaries, images, external attachments or every possible secret format. Never rewrite history, delete records, rotate credentials or change permissions on the basis of a heuristic scan without the appropriate decision and verified recovery plan. If a probable secret was published, hold further publication and arrange authorized remediation.

## Qwen 4 35B implementation guidance

Use typed records, one stable fact ID, explicit evidence class and observation/update timestamps. Validate exact state and dates before returning a value. Never treat unknown, pending or conflicted as verified. Do not claim independent corroboration from an owner statement. On a conflict, preserve original references and dates; ask for only the missing prerequisite. Use a narrow private lookup with readback rather than copying a complete profile. Keep credentials in the appropriate vault, personal files in the protected owner store and generic examples in source. Test missing evidence, future observation, duplicate IDs, conflicting evidence, stale state, fabricated completion, private path and credential leakage. The guide does not install a profile manager or expand access.

See [computers and permissions](COMPUTERS_AND_PERMISSIONS.md), [context continuity](CONTEXT_CONTINUITY.md), [reliable handoffs](RELIABILITY.md), and [security policy](../SECURITY.md).

For a practical job search application, see [autonomous job applications and account setup](AUTONOMOUS_JOB_APPLICATIONS.md).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Writing credit: Astra, OpenAI assistant; exact served model revision unavailable. See [the section attribution record](SECTION_ATTRIBUTION.json).
