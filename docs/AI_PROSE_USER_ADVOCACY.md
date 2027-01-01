---
type: guide
title: AI prose and user advocacy
id: GUIDE35
tags: [writing, advocacy, privacy, typography, resume, documentation, model_review, costs]
status: documented_workflow
---
# AI prose and user advocacy

You want an AI to write something that sounds appropriate for you and helps you accomplish your goal. You do not want its private notes, generic filler or unnecessary negative language to appear in a resume, complaint or program. This guide explains how to spot those problems and ask for better output.

**Use case PR01.** Write for the actual user and reader, rather than allowing private deliberation or generic model wording to become part of an outgoing document or product. This guide incorporates the public [AI Prose standard](https://github.com/PurpleIndustriesAI/AI_Prose) and [client advocacy guidance](https://github.com/PurpleIndustriesAI/AI_Prose/blob/main/docs/CLIENT_ADVOCACY.md). Sources and examples checked January 1, 2027 UTC. The examples are anonymous paraphrases of recurring editorial corrections, not private records or claims about a particular person.

## Table of contents

* [Make technical writing easy to read](#make-technical-writing-easy-to-read)
* [Immediate user prompt](#immediate-user-prompt)
* [Typical failures and better wording](#typical-failures-and-better-wording)
* [When an AI writes instructions to itself instead of the reader](#when-an-ai-writes-instructions-to-itself-instead-of-the-reader)
* [Write from the intended author’s perspective](#write-from-the-intended-authors-perspective)
* [AI instructions and verification](#ai-instructions-and-verification)
* [Products, models, cost and evidence](#products-models-cost-and-evidence)
* [Contributors and verification](#contributors-and-verification)

## Make technical writing easy to read

Use plain language as a suggested writing style. The official [ASD Simplified Technical English site](https://www.asd-ste100.org/) describes a controlled language designed for technical documentation. Take inspiration from its focus on understandable wording. This guide does not claim formal conformity with ASD-STE100 or reproduce the standard.

For a person new to AI, explain the term before using it. Prefer short sentences, familiar verbs, one main idea per sentence and one action per numbered step. Explain what happens and why, then give the exact instructions. Keep exact product menu labels, code, source links and names where needed.

| Before | Easier to read |
| --- | --- |
| Full local engineering workflow | Use the AI to edit, build and test software on your computer. |
| Native acceptance | Open the actual app and check that the change works. |
| Durable job record | Save the job and what still needs to happen. |
| Reconcile an uncertain effect | Check whether the action happened before trying it again. |

## Immediate user prompt

> Draft the requested letter, resume or app text in my voice. Lead with the outcome and strongest supported evidence. Keep private editorial notes out of the delivered document. Preserve actual required facts and conditions. Remove unnecessary hyphens and dash punctuation from prose, while preserving exact technical identifiers and quotations. Review the actual rendered output. Do not send or publish a draft just because it is ready.

## Typical failures and better wording

| Situation | Unhelpful output | Corrected output and acceptance |
| --- | --- | --- |
| Resume education | An unsolicited note that an applicant did not graduate | List the verified credential or relevant coursework accurately. Keep unsupported awards out and keep private editorial notes out of the employer copy. |
| Claim or negotiation | An unnecessary argument for denying the client's request | Present the documented facts, the requested remedy and the actual outstanding condition. A private review note can evaluate weaknesses separately. |
| Credit estimate | Repeated negative statements about what is not proven | Estimated credit: $125, pending itemized reconciliation. This is a fictional amount; the actual evidence must determine the number. |
| Release update | Generic cautionary paragraphs or internal prompt language in visible product copy | Setup instructions are available. Native installer tests are pending. Use an accessible material limitation label only where an actual feature differs from the request. |
| Graphics or prose | Decorative hyphens, en dashes and em dashes that the project did not request | Rephrase naturally with spaces, commas or full stops. Preserve exact code, source links, model identifiers, technical literals and valid quotations. |

User advocacy is not permission to fabricate a credential, omit a material fact, invent a refund or conceal a required disclosure. An accurate and useful draft does not need to argue the opposing party's case. Review genuine counterevidence privately where appropriate, then preserve any material condition needed for the outgoing claim to remain accurate.

## When an AI writes instructions to itself instead of the reader

An AI sometimes writes a useful explanation, then appends a sentence meant to control its own behavior. This can make a public guide sound like a developer prompt. Two real examples from an earlier version of this guide are below.

| Earlier sentence | Better human wording |
| --- | --- |
| Report actual context telemetry only when it is exposed. | The remaining context may not be visible in your app. |
| Do not infer billing from a successful computer operation. | Check your usage dashboard to see how much of your plan allowance is left. |
| This is not a guarantee of unlimited usage, free compute, local computer control, or availability on every plan. | Each plan has its own limits and available features. |
| Source checks are documentation checks, not native deployment. | Documentation checks passed. (For a documentation project, there is no reason to mention deploying software.) |

A contrast such as “Rather than claiming...” can make a useful update sound like an unsolicited warning. Review the actual outcome, not an imagined bad result. For example: “The patch passed the source tests. Next, test the installed app.” State any material uncertainty plainly beside the evidence it affects. The wording cue does not establish an unwanted product limitation; check the actual behavior.

Reader instructions explain how a person can achieve a result. Agent instructions define how the AI should behave. Keep the second kind in a clearly named section after the explanation, or in a linked technical page. A necessary limitation can be explained once in natural language beside the relevant feature.

## Write from the intended author’s perspective

If I am publishing a guide under my name, write it in my voice. Use first person for experiences and recommendations I actually shared, and address the reader as you when explaining a task. For example, if I experienced a stall, write “I experienced a stall in the app.” If another person performed a test, describe what the test showed and keep their credit in the evidence record.

Keep the original evidence, unknowns, measurements and permissions accurate. Maintain the writer, executor and reviewer credits in the attribution record. Use a linked table of contents near the beginning of every guide so readers can find sections without scrolling.

## AI instructions and verification

1. Read the target project's existing writing, developer and security rules. Identify the actual recipient, purpose and approved context.
2. Separate supported evidence from internal deliberation. Draft the strongest accurate version from the user's perspective. Use positive, specific status statements and place meaningful limitations beside the claim they affect.
3. Audit scope drift in proposed app features and prose using [limitation review cues](LIMITATIONS.md#prose-cues-for-scope-drift). Words such as only or I won't can signal an unwanted restriction; test the actual behavior rather than disabling controls because a phrase matches.
4. Scan human sections for internal imperatives, repeated defensive disclaimers and instructions that address a model instead of the reader. Rewrite them as useful explanations, or move them to the agent section. Then run a deterministic punctuation check on authored prose, then inspect every rendered page, label, graphic, footer and export. Exclude exact technical syntax and original quotations deliberately, not an entire file indiscriminately. Preserve actual credentials, source attribution and document meaning.
5. Inspect the exact deliverable for private review comments, tracked changes, hidden tabs, metadata and internal notes. Remove those from the outgoing copy while preserving the original evidence and truthful qualifications. Do not treat a rendered preview as proof of what is attached or sent.
6. Return a concise receipt with the requested outcome, source, actual rendered check, model and tool, changed fields, observed result, any material remaining limitation and next action. Ask the owner to review the exact outgoing item before any necessary separate delivery approval.

## Products, models, cost and evidence

Use a Dot or ordinary ChatGPT Chat for the writing and direct review where supported. Use eligible Astra workers for independent source or style review. Codex or Work may be needed for an actual document render or app code change, and a qualified local model such as Qwen may use a small deterministic punctuation and privacy fixture. Record the actual product, model, elapsed time and output validation. Direct Dot work, separately launched ChatGPT Work or Codex tasks, and local compute have different usage and cost treatment; consult [current costs](COST_MINIMIZATION.md) and [measured benchmarks](USAGE_BENCHMARK.md). No live writing benchmark or account charge was measured for this guide.

The table above is a proposed teaching fixture. Positive validation requires the actual final output to preserve evidence, contain no private editorial notes, and satisfy the requested style without introducing unsupported claims. Author: Orion, OpenAI assistant, exact served model revision unavailable.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Orion, OpenAI assistant; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Section specific contributions: Make technical writing easy to read (Orion, OpenAI assistant; exact served model unavailable).
