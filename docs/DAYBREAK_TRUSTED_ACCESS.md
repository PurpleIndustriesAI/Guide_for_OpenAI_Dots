---
type: guide
title: OpenAI Daybreak Trusted Access for defensive cybersecurity
tags: [daybreak, cybersecurity, trusted_access, blue, red, assurance, security_keys, model_access, defensive_review, costs, Qwen4]
status: documentation
---
# OpenAI Daybreak Trusted Access for defensive cybersecurity

If you work in cybersecurity, some legitimate defensive tasks need more specialized AI assistance than ordinary code review. Daybreak is a trusted access route for eligible users. This page explains what it is for, what you need to check before using it, and how to choose the appropriate workflow.

Official public references checked January 1, 2027 UTC. This independent guide explains eligibility, actual approved model access and a secure defensive workflow. It is not an application, proof of individual enrollment, a credential, an unrestricted security tool or a promise of reduced refusals. Always check the current program controls and your actual eligible account.

## Table of contents

* [Which route fits your work?](#which-route-fits-your-work)
* [Blue for individuals: human setup](#blue-for-individuals-human-setup)
* [Blue and Red for organizations](#blue-and-red-for-organizations)
* [Which model is actually supported?](#which-model-is-actually-supported)
* [Costs and budget](#costs-and-budget)
* [Bounded defensive workflow: fictional repository review](#bounded-defensive-workflow-fictional-repository-review)
* [Contributors and verification](#contributors-and-verification)

## Which route fits your work?

| Route | Appropriate scope | Availability |
| --- | --- | --- |
| Standard | Routine secure development, threat modeling, code review, patching and defensive planning | Ordinary eligible ChatGPT or Codex capabilities and safeguards |
| Daybreak Blue | Authorized vulnerability triage, defensive code review, incident response and remediation | Individual or organization approval, with supported models and security controls |
| Daybreak Red | Advanced authorized defensive assessments and specialist research | Invitation for organizations, security review and separate provisioning |
| Daybreak plugin in Codex | Defensive source scanning, triage and patch preparation | The ordinary plugin can be used without Trusted Access approval; restricted features need their own approval |

Start with the ordinary secure development route for a normal source review. Choose the least expansive verified route that meets the actual objective. Official references: [Trusted Access overview and model table](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access), [requirements](https://help.openai.com/en/articles/20001734-openai-daybreak-trusted-access-requirements), [cyber safety guidance](https://learn.chatgpt.com/docs/cyber-safety), and [usage policies](https://openai.com/policies/usage-policies/).

## Blue for individuals: human setup

1. Open the official [requirements page](https://help.openai.com/en/articles/20001734-openai-daybreak-trusted-access-requirements) and use its individual application link. You must be at least 18, located in a supported region and using an eligible paid personal account such as Plus or Pro. Account eligibility is not approval.
2. Use the official verification interface. Identity checks may require government photo identification and a live selfie. Complete these personally. Do not send identification images, verification material or account security credentials to an AI assistant or a repository.
3. Enroll in Advanced Account Security as required by the application. Use a certified physical FIDO2 security key and a second key or passkey. At least one must work across devices; software or synced passkeys are backup options only. Retain your recovery options securely and do not disable existing protections to remove a sign in step.
4. Confirm that OpenAI has actually approved the intended account. Sign in with the physical security key for the session in which Blue will be used. A session opened with another method may require another physical key check. The user completes this through the official sign in interface.
5. Use the approved ChatGPT account on a supported ChatGPT or Codex surface. Individual approval does not include API access, including Codex sign in with an API key. An approved account is not proof that the selected model or another surface has the capability. Check the actual model and available controls.

If a security key is unavailable, use the supported account recovery or normal official support route. Do not share a key, passkey, session token, or browser profile with a model or worker. A stolen password should not be enough to activate your trusted access. Report suspected compromise through official support and contain the affected accounts or access within the applicable policy.

## Blue and Red for organizations

An organization owner requests Blue through the official Status and Access application, verifies the business, describes the intended internal work and agrees to applicable program terms. The owner or administrator provisions eligible user access and the API organization owner provisions eligible named projects. A single application can cover linked ChatGPT and API organizations, but enabling individual users and projects remains separate. A free email address cannot start the documented business verification flow. The organization should use phishing resistant authentication and relevant workload or network restrictions as advised for Blue.

Red is not an individual upgrade. It requires an invited organization, previous Blue approval, a separate review and appropriate security controls. The published requirements include a current SOC 2 Type II report, ISO 27001 certificate or approved equivalent; managed encrypted and updated devices with endpoint protection; monitoring, incident handling and permission review. Phishing resistant MFA or SSO is required for Red requests in ChatGPT and signed in Codex, and for creation of Red API keys. SMS and authenticator codes do not meet that Red requirement. Report a credential leak or unauthorized access promptly to OpenAI and contain it.

For organization API access, use approved named projects rather than the default project. The required future Red API network or workload controls are listed below. Individual Blue approval does not authorize this route. Zero Data Retention is separately approved; where applicable, verify Private Safety Processing status is Validated before using dedicated Cyber models or the reduced refusal setting on the relevant newer general models. It does not grant separate model access. See [official API guidance](https://developers.openai.com/api/docs/guides/daybreak).

## Which model is actually supported?

The official table distinguishes approval from request activation and model availability. Model labels are given in readable form here; the exact model ID for a specific API request must be taken from the official API reference. This table describes the public tier rules, not any user's entitlement.

| Model family | Standard | Blue alone | Red |
| --- | --- | --- | --- |
| Earlier supported mainline, GPT 6 Luna, GPT 6 Sol | Standard | Reduced refusals when enabled | Reduced refusals when enabled |
| GPT 6.1 Sol, GPT 6.1 Terra, GPT 6 Astra | Standard | Standard | Reduced refusals when enabled |
| GPT 6.2 Astra, GPT 6.2 Sol, GPT 6.3 Astra | Standard | Standard | Reduced refusals when enabled |
| GPT 5.5 Cyber | Unavailable | Unavailable | Existing approved access only |
| GPT 5.6 Cyber, GPT 6 Cyber | Unavailable | Unavailable | Eligible specialist access, subject to surface and activation |
| GPT 6.2 Cyber | Unavailable | Unavailable | Additional model approval required |

A Blue enabled user or project within a Red approved organization or workspace can receive reduced refusals with the listed newer general models when the request is enabled. Blue alone outside that organization still has standard safeguards on those newer models. In Codex the two dedicated GPT 6 Cyber families require separate approval for the selected model; in the Responses API, eligible Red organizations have GPT 6 Cyber access and GPT 6.2 Cyber requires extra model approval. A request setting does not switch the model, grant permissions or remove other safeguards. GPT 6.1 Terra in Chat Completions uses standard safeguards. The [current official tier table](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access) and [API reference](https://developers.openai.com/api/docs/guides/daybreak) are the authoritative details.

### Important dates to revisit

The public program pages were checked January 1, 2027 UTC. The provider lists the future dates below without an exact UTC activation hour. Treat them as announced changes rather than accomplished changes or guarantees about your client.

| Date | Announced control change |
| --- | --- |
| January 4, 2027 | Plan to enable and lock Daybreak for eligible Codex users on supported models. |
| January 19, 2027 | Plan to remove the Codex toggle; admin scope remains. Plan to change the Responses API omission default for GPT 6.1 Terra, GPT 6.2 Astra, GPT 6.2 Sol and GPT 6.3 Astra to the highest applicable project tier. Explicit standard safeguard choice remains available. |
| January 30, 2027 | Red API models are scheduled to require workload identity federation (WIF), IP allowlisting or both. When using the IP route without WIF, each request requires the documented short lived credential. |
| February 1, 2027 | The older API model `gpt-5.5-cyber-preview` is scheduled for retirement. |

Until the announced changes take effect, use the current official controls and verify the actual client. Where the Codex Advanced model picker exposes Daybreak, check the setting with the appropriate approved user. A missing toggle is not an entitlement diagnosis. For API users, the provider documents the exact access setting `access_programs.cyber` and the separate model field; review the current [API guide](https://developers.openai.com/api/docs/guides/daybreak) rather than assuming a default. No API call or access change is required to read this document.

## Costs and budget

Listed subscription prices at the time checked: Plus $20 monthly, Pro 100 $100, Pro 200 $200 and Pro 500 $500. See the official [Plus plan](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus) and [Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers). Paid account eligibility does not promise program approval or extra usage. These are plan prices, not a separate Daybreak charge. A distinct program fee or specific organization quote is unknown from the reviewed pages. Ask the account team if applicable; do not infer that access is free.

API billing is separate from a ChatGPT subscription. As examples of published Standard rates in USD per million text tokens for up to 272,000 input tokens, GPT 6 Cyber is $20 input, $2 cached input and $100 output; GPT 6.2 Cyber is $40 input, $2 cached input and $200 output. Larger contexts, cache writes, tools and other applicable rates can differ. Check [API pricing](https://developers.openai.com/api/docs/pricing), [GPT 6 Cyber](https://developers.openai.com/api/docs/models/gpt-6-cyber) and [GPT 6.2 Cyber](https://developers.openai.com/api/docs/models/gpt-6.2-cyber). No cost was incurred or account meter read for this source guide. Track actual route, authorized budget and completed outcomes as described in [cost and usage](COST_MINIMIZATION.md).

## Bounded defensive workflow: fictional repository review

The owner has a small fictional source repository and asks for a review of an ordinary validation function. It accepts a document title and should reject missing or empty strings before saving anything. The requested job is local source review only, with an explicit scope, no external request, no production access and no live data.

1. The Dot records the job, approved repository and revision, allowed files, exact acceptance checks, budget and owner. Do not assume the Dot inherits personal or organizational Daybreak access. Select an independently verified eligible surface, identity and model when additional approved capability is necessary.
2. Read the fictional validation function and existing tests. Reproduce the missing or empty string failure with the local test fixture. Propose the smallest correction and preserve legitimate existing inputs.
3. Assign a distinct reviewer to check the exact change, positive and negative cases, no extra permission or network call, and rollback. Keep finding evidence separate from model confidence and quote only an appropriate minimal source excerpt.
4. If the job requires deployment, use an authorized target worker and verify the intended effect through the normal reviewed release path. Otherwise complete it as a source review only. An approved security model is not authorization to access another system.
5. Record the actual result and next bounded action. If a safeguard blocks a permitted task, examine the available notice and official reporting or support route. Never evade controls by changing prompts, accounts or proxying restricted access.

### AI and Qwen instructions

~~~text
Use only the owner authorized fictional repository and exact revision.
Review the title validation source and its local tests. Do not access
external systems, secrets, credentials or production information. Return
one finding with file reference, expected and observed result, smallest
patch, independent tests and exact rollback. Preserve all existing access
checks. If the selected surface or permission is uncertain, hold that
operation and continue only independent authorized source work.
~~~

The Dot coordinates and verifies actual receipts. A qualified source worker or local model follows the same bounded contract. A direct security review is not a permission grant, individual enrollment proof or service for downstream users. For organizations, restrict program use to the approved internal security purpose. Do not resell or expose it to third party customers, external accounts or customer traffic.

See [computers and permissions](COMPUTERS_AND_PERMISSIONS.md), [developer workflow](WORKFLOW.md), [reliability](RELIABILITY.md) and [source register](SOURCES.md). Author: Astra source research, exact served model unavailable. No program enrollment, security key operation, external cybersecurity testing, model execution or account change was performed for this guide.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
