---
type: guide
title: Avoid unrequested restrictions and disclose material limitations
tags: [accessibility, limitations, acceptance, compatibility, privacy, Qwen4]
status: documentation
---
# Avoid unrequested restrictions and disclose material limitations

Use the requested outcome and agreed acceptance criteria as the design target. Do not quietly add restrictions, disabled controls, forced workflows or hidden prerequisites that the user did not request. This is sometimes called an antifeature. A legitimate boundary for safety, privacy, security, authorization or real compatibility is not itself a defect and must not be removed to improve a completion score.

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
