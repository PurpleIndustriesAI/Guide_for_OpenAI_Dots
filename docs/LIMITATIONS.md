---
type: guide
title: Avoid unrequested restrictions and disclose material limitations
tags: [accessibility, limitations, acceptance, compatibility, privacy, Qwen4]
status: documentation
---
# Avoid unrequested restrictions and disclose material limitations

## Table of contents

* [What happens and why you should care](#what-happens-and-why-you-should-care)
* [Instructions for the agent](#instructions-for-the-agent)
* [Resolve the behavior, not just the warning](#resolve-the-behavior-not-just-the-warning)
* [Prominent and accessible disclosure](#prominent-and-accessible-disclosure)
* [Machine readable register](#machine-readable-register)
* [Persistence without bypass](#persistence-without-bypass)
* [Acceptance requirements](#acceptance-requirements)
* [Qwen 4 35B and routine worker guidance](#qwen-4-35b-and-routine-worker-guidance)
* [Scope and provenance audit](#scope-and-provenance-audit)
* [Prose cues for scope drift](#prose-cues-for-scope-drift)
* [Contributors and verification](#contributors-and-verification)

## What happens and why you should care

Imagine asking an AI to make a new export button. It builds the button, but quietly decides that you should only be able to export to one folder. You did not ask for that limitation, and it makes the app less useful. This is the kind of unrequested change we call an **antifeature**. The same problem can occur when an AI adds a review screen, changes a default or inserts unnecessary disclaimers into documents.

Sometimes the AI is describing a real requirement, such as a website sign in or permission to access another person's files. That is different from an unwanted product design choice. You should be able to see why a restriction exists, what it changes and what action is available to you.

If your app behaves differently than you requested, ask your Dot:

> Show me the features or restrictions you added beyond my request. Tell me what they do and why they exist. Mark their source code and show me how you will test the correction. Keep required protections working.

You should get a clear comparison of what you asked for and what the current app actually does, with prominent labels beside any significant unexpected behavior.

See [manual approvals and autonomous work](AUTONOMY_AND_APPROVALS.md) for everyday examples of repeated approval questions, actual safety requirements and unwanted product restrictions.

## Instructions for the agent

Use the requested outcome and agreed acceptance criteria as the design target. Do not quietly add restrictions, disabled controls, forced workflows or hidden prerequisites that the user did not request. A legitimate boundary for safety, privacy, security, authorization or real compatibility is not itself a defect and must not be removed to improve a completion score.

## Resolve the behavior, not just the warning

1. Compare requested behavior with actual behavior on the approved target. Record the exact source or configuration location, reproducible observation, practical impact and who can resolve it.
2. If a restriction is avoidable and unrequested, correct the smallest relevant code or configuration within authorized scope. Retest the original behavior, existing permissions and other established functionality. Do not disguise the issue with documentation, a disabled control or a new warning.
3. If the boundary is necessary or its cause is uncertain, preserve it. Explain the specific reason, scope, supported alternative and recovery path. Do not promise a capability the product cannot support.
4. While any material limitation remains, disclose it in the affected view and relevant documentation. Use a stable searchable ID, category, tags, source locator, actual effect, next action, acceptance evidence and rollback reference. Keep the record open until the expected behavior is verified or the retained boundary is explicitly documented.

## Prominent and accessible disclosure

On an application surface that supports accessible styling, use a **bold red limitation badge** and visible explanatory text near the affected action. Verify contrast, focus behavior, keyboard navigation, screen reader name and visibility in supported themes and sizes. Color alone must not be the only indication. A small red icon or a tooltip alone is insufficient.

On GitHub or other surfaces without supported color styling, use a plain visible label and a supported warning callout. Do not rely on custom Markdown color CSS or claim that GitHub will render red text.

> [!WARNING]
> **Limitation [LIMIT001]: Export selection is currently restricted.**
> The fictional exporter ignores the chosen destination because a default folder was added without a requirement. The proposed correction restores destination selection; it does not expand filesystem permission.

A retained boundary must be equally visible when it materially changes the requested outcome:

> **Limitation [LIMIT002]: External upload requires separate approval.**
> Prepare and review the local file first. The connected destination needs an authorized upload request.

## Machine readable register

The [fictional example register](limitations.example.json) demonstrates stable IDs, classification, impact, disclosure, source locators, status, next step, model attribution and evidence. It does not describe an actual app defect or installed feature. Keep real logs, private locations, credentials and account identities outside public repositories. A source locator can be a relative file and symbol or a public issue reference; never expose sensitive access details.

Use classification and status separately. An unrequested restriction can be under investigation, planned for removal or verified removed. A necessary boundary can be retained and documented. Do not mark a limitation removed from an instruction, a test plan or a source commit alone. Require evidence of the actual intended behavior and retain the original regression.

## Persistence without bypass

If a supported route fails, try distinct, reasonable alternatives within the approved scope and available attempt and spending limits. Check existing authorized sessions, connectors, local or cloud tools, and independent evidence before declaring a blocker. Record each attempt and result; avoid blind retries or uncertain duplicate effects. Permission denial, owner approval, security boundaries and uncertain writes remain binding. Continue independent authorized work while a genuine dependency is held. See [troubleshooting](TROUBLESHOOTING.md) and [reliable receipts](RELIABILITY.md).

## Acceptance requirements

* Reproduce the discrepancy and verify the candidate restores the requested behavior without removing protection or creating an unrequested side effect.
* Test the exact supported entry point on the intended target, including narrow and wide layouts and accessibility of any retained badge. The ID, reason, impact and alternative must remain readable without color.
* Confirm the source revision, artifact, independently reviewed regression, installation and actual observed effect separately. Test rollback in a safe fixture.
* For necessary boundaries, confirm the protected action stays held without authority, and the supported authorized alternative remains available.
* For a failed retrieval, verify distinct supported attempts and accurate terminal evidence, not repeated identical calls or a fabricated source.

These are implementation and review requirements. Passing the guide's static examples is not proof of a deployed policy, accessible interface or live task.

## Qwen 4 35B and routine worker guidance

Read the job scope and register before changing an application. Treat classification as evidence based, not as permission. Record the original behavior and exact acceptance test; make one bounded patch with rollback and verify readback. Preserve required safeguards. If a route fails, distinguish missing capability, temporary failure, denial and unknown write effect before selecting a supported alternative. Report which actual effect was verified, which is still held and the next concrete action. Do not invent a source identifier, model or receipt.

Model attribution: OpenAI assistant; exact served model revision unavailable. Fictional examples and static documentation checks only.

## Scope and provenance audit

An antifeature review begins with the original request and every approved amendment. Compare the actual delivered application, configuration defaults, UI, documentation and tests against that specification. Material additions that were never requested or approved deserve the same scrutiny as restrictive behavior. A proposed convenience feature that changes results, adds a dependency, introduces new data collection, changes default controls, or creates extra development and maintenance work is an unrequested addition until reviewed. Do not assume good intentions authorize it.

| Classification | Review decision |
| --- | --- |
| Avoidable unrequested constraint | Correct the governing behavior within scope, verify original functionality and preserve safety. |
| Unrequested addition | Disclose the new behavior and effect on development before adoption. Hold or remove it if scope has not been approved. |
| Necessary boundary | Retain the actual protection and explain what the user can do through supported routes. |
| Unsupported capability | State the exact missing integration or compatibility, not an invented cause or a promised feature. |
| Unresolved cause | Record the observation and uncertainty; obtain source or native evidence before deciding. |

Approval and classification are separate. Record whether the owner approved the addition. A proposal may be useful and later approved; preserve the original decision and dated approval reference in the private job record. Approval of a feature does not waive mandatory protections or create access. Do not add a restriction solely to satisfy a model preference. Do not remove a safeguard solely to satisfy a completion metric.

### Mark the governing source

1. Record the requested and actual behavior, user impact, development impact, accountable owner, originating model and known revision. Use unknown if provenance was not recorded.
2. For project owned implementation, cite the actual file, symbol and line range at an exact source revision. Where safe and appropriate, put the same stable ID in a source comment adjacent to the governing check, and link the test and change record. Never make a comment look like a runtime capability or a permission grant. If moving code, update the locator and verify the referenced bytes.
3. For external platforms, use public official documentation and the exact relevant section. Do not expose internal instructions, private paths, account information or conjectured rules. For a cause that remains unknown, state that plainly; do not invent a source line or substitute an unrelated control.
4. Keep the visible label near the changed action before the user reaches the unexpected behavior. Use bold red text on a contrasting background or a conspicuous badge with accessible text, not color alone. For GitHub Markdown use a supported warning callout, not an unsupported color claim.
For an app that supports HTML, an illustrative badge can use white text on dark red. It remains readable when color is disabled:

```html
<strong class="scopeNotice">Unrequested addition [LIMIT003]</strong>
<p>Automatic sorting changes report order. Owner review pending.</p>
```

```css
.scopeNotice { color: #ffffff; background: #a11224; font-weight: 700;
  padding: 0.25rem 0.5rem; display: inline-block; }
```

The white text and dark red background have a calculated contrast ratio of about 7.99 to 1 using WCAG relative luminance. This is an illustrative CSS fixture, not a rendered accessibility test. Verify the actual theme, zoom, focus and assistive technology behavior before release.

5. Review the original acceptance test, negative tests for retained protection and unrelated functions, update or rollback behavior, keyboard and screen reader accessibility and actual target readback. Retain open scope until the observable behavior or documented boundary passes. Update index, release notes, register and provenance together.

> [!WARNING]
> **Unrequested addition [LIMIT003]: Automatic sorting.**
> Fictional proposal only. It changes report order and adds compatibility testing. Keep the existing order while the owner reviews it.

> **Material limitation [LIMIT004]: Local draft only.**
> The public schedule manager source emits a draft, not an external registration. [Actual governing source at the reviewed revision](https://github.com/PurpleIndustriesAI/Guide_for_OpenAI_Dots/blob/7258088b370fe0c42bf1d623de50c7dd79f4879d/apps/local_schedule_manager/dots_schedule/store.py#L152-L166) ([current source](../apps/local_schedule_manager/dots_schedule/store.py#L152-L166)). The register pins the source revision and blob; check it again after code changes.

> **Material limitation [LIMIT005]: Device connection required.**
> Use the normal device connection and authorization process described in [official computer connection guidance](https://learn.chatgpt.com/docs/dots/computers-and-apps). This is an external documented boundary, not a project owned check.

> **Material limitation [LIMIT006]: Destination result unknown.**
> Fictional example. No governing source is established. Read the original attempt and destination state before retrying.

The [extended example register](limitation_register.example.json) separates fictional proposals and uncertainty, a real public source observation and an official external boundary. The original [fictional register](limitations.example.json) remains available for the simple two record exercise. The new sample is a static documentation artifact, not evidence that a product is installed or a user has granted permission. Source observation for LIMIT004 is not a runtime provider test. Official external documentation for LIMIT005 is not proof of any account connection.

### Copyable review prompt for a human or Qwen 4 35B

> Read the accepted request and subsequent approvals. List each material change outside scope and any previously requested behavior blocked or altered. For each use one stable ID, exact source evidence if project owned, official public source if external, unknown where evidence is missing, origin and owner approval, practical and development impact, next action, test and rollback. Do not apply proposed expansions or remove necessary controls. Correct the smallest authorized avoidable defect, verify its actual effect, preserve the original result and have an independent worker inspect the exact patch. Return the stage and evidence, not a claim of deployment from source tests.

Astra authored this audit extension; exact served model unavailable. External documentation reviewed January 1, 2027. No actual device, account, policy or application changed by this documentation.


## Prose cues for scope drift

A model often reveals an unrequested decision through its wording before the behavior appears in code. Review phrases such as **keep separate**, **distinguish**, **only**, **rather than**, **requires approval**, **draft only**, **not yet**, **instead of** and **do not automatically**, **I won’t**, **I can only** and **I will not**. These phrases are review triggers, not proof of a defect. Ordinary factual distinctions may be necessary for an accurate result; do not remove them merely because they match a phrase.

For each cue, find the actual claim and map it to the original request, amended scope, governing code or documented external requirement. If the model invented a new restriction, extra workflow, altered default or material separation without authority, label that behavior prominently as an unrequested addition or avoidable constraint. If it describes a required safeguard, retain it and label the practical effect. If it is merely a distinction between evidence levels, no product behavior changed; record that finding and avoid presenting it as an implemented restriction.

> [!WARNING]
> **Review cue [CUE001]: Keep separate.** A model proposes splitting a resume library into different collections. Inspect whether that changes search, import or the requested user experience. If it creates an unrequested separation, link the governing storage and search code and label the impact. An evidence label by itself does not prevent access to a public example.

> [!WARNING]
> **Review cue [CUE002]: Requires approval.** Inspect whether the model added a review step to an ordinary authorized operation. Identify the actual function or documented external requirement, and label any material additional step. Preserve approvals that genuinely apply; never invent or bypass them.

> [!WARNING]
> **Review cue [CUE003]: I won’t, I can only, I will not.** A model may be declaring an invented limitation or refusing a requested workflow. For example, the wording “I won’t treat an unchanged rounded usage meter as proof of free execution” is a cue to review. Inspect what the user asked and whether the model added a restriction to a product or action. In this example the statement describes the limits of measurement evidence; no behavior changed. State the positive fact instead: “The rounded meter remained unchanged; attributable cost is unknown.” When an actual unrequested feature limitation exists, label its impact in the register and correct it through normal review. Required protections remain in force.

Run this audit on a proposed change, the final diff, resulting UI text, defaults and tests. A model must not replace requested functionality with a different workflow without surfacing the proposed change. Track confirmed behaviors in the same limitation register with stable IDs and exact source evidence. A text match alone must never automatically change code or permissions.

Author: Orion, OpenAI assistant, exact served revision unavailable. Synthetic wording examples, no real applicant data.

### Review cue [CUE004]: Contrast with a hypothetical claim

> “Rather than claiming...” is a review cue. The wording can frame an imagined bad action as a contrast and shift from the requested outcome to an unsolicited constraint. Check whether any actual feature, default, permission or requested behavior changed. A cue alone is not proof of an antifeature. A factual uncertainty that matters to the result still belongs in the explanation.

For example, say: “The patch passed the source tests. Next, test the installed app.” This gives the verified outcome and the next action without implying a new restriction. If a real unwanted product limitation exists, record its effect and governing source. Preserve necessary safeguards.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: OpenAI assistant; exact served model and worker label unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Section specific contributions: What happens and why you should care (Orion, OpenAI assistant; exact served model unavailable); Scope and provenance audit (Astra source worker; exact served model unavailable); Mark the governing source (Astra source worker; exact served model unavailable); Copyable review prompt for a human or Qwen 4 35B (Astra source worker; exact served model unavailable); Prose cues for scope drift (Orion, OpenAI assistant; exact served model unavailable).
