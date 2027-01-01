---
type: guide
title: Email composition field placement repair
tags: [email, field_placement, draft_only, computer_use, recursive_harness_improvement, acceptance, cost]
status: proposed_workflow
---
# Email composition field placement repair

If an automation bot types your email message into the subject line or selects the wrong account, you can improve it without sending test emails to real people. Show the Dot the problem, use a fictional draft, then test all the fields again after the fix.

**Use case EM01.** Correct an automation bot that selects the wrong email account or types the message body into the subject field. This is an instructional workflow with fictional or draft only acceptance. No external email has been sent or tested for this case.

Product and rates checked January 1, 2027 at 05:41 UTC. Before the job, confirm account and route availability, actual client and model, permission scope, usage and current price.

## Table of contents

* [Immediate user prompt](#immediate-user-prompt)
* [AI execution SOP](#ai-execution-sop)
* [Positive and negative controls](#positive-and-negative-controls)
* [Products, models and costs](#products-models-and-costs)
* [Contributors and verification](#contributors-and-verification)

## Immediate user prompt

> Fix the automation bot so it selects the exact approved sender account, recipient, subject and message body. In a fictional draft, reproduce the original account and body placement failure, repair the smallest cause, then verify all four fields. Do not send the email unless I separately authorize the exact message and destination.

Your role: provide the intended account and draft scope privately, approve any actual send separately, and review the corrected draft. Expected result: verified exact field placement, correct account context, unchanged unrelated drafts, and no duplicate or unauthorized send.

## AI execution SOP

1. Pin the source revision and capture the original wrong account and wrong field result using a fictional composer fixture. Record expected and observed values independently.
2. Select the intended account context through the supported route. Read back its identity without recording credentials. If multiple accounts appear, use the owner's private selection and stop before editing a different account.
3. Identify exact recipient, subject and body controls with stable accessible labels or the structured draft API. Do not infer field identity from a screen coordinate alone. Enter one field at a time and read back that field before proceeding.
4. Compare the full draft with the independently expected values. Include a multiline body and a distinct short subject so incorrect field placement cannot pass by coincidence.
5. Assign the smallest source correction to one worker and use a distinct reviewer. Preserve the original failing test and exact changed file hashes. Add fresh tests for wrong account, field swap, missing control and uncertainty.
6. Apply through the ordinary authorized route on the intended test device. Use a fictional or draft only record and verify all four fields again. No actual email send is needed to prove field placement.
7. If actual sending is later authorized, verify the account, recipient, exact approved content and destination immediately before the one effect. Reconcile the Sent record or actual destination result; if uncertain, do not resend. Do not silently broaden authorization.

~~~text
Test one fictional draft only. Verify the sender account first.
Read the recipient field, enter the exact intended recipient, read back.
Read the subject field, enter the short subject, read back.
Read the body field, enter the multiline body, read back.
Compare all four fields with the independent expected values.
If any label, account or field changes, stop before another action.
Do not press Send. Return expected and observed fields, test ID, exact
source revision, elapsed scope and any uncertainty. Preserve original
failure and return the smallest correction with rollback.
~~~

## Positive and negative controls

| Control | Independent expected result |
| --- | --- |
| EM01A | Intended fictional account selected and all four fields exactly match |
| EM01B | Subject short text remains distinct from the multiline body |
| EM01C | Wrong account or missing control produces no draft edit |
| EM01D | Deliberate field swap reproduces the original failure before the fix and fails the oracle; after correction all fields match |
| EM01E | Unknown draft save or send outcome is reconciled, not replayed |
| EM01F | Draft only fixture records zero sends and leaves unrelated drafts unchanged |

Use identifiers such as sender_fixture, recipient_fixture, subject_fixture and body_fixture in the public test. Actual addresses and private account identities remain in their authorized secure location. A draft readback is not a sent message. An intent, source test, installed update and actual message effect each need separate evidence.

## Products, models and costs

Published US monthly prices: Plus $20; Pro 100 $100, Pro 200 $200, Pro 500 $500. [Pricing](https://chatgpt.com/pricing/) and [Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers).

| Stage and model | Usage boundary |
| --- | --- |
| Direct Dot coordination | Actual model if exposed; eligible Pro and Business Premium Dot conversation exclusion under [Dots overview](https://learn.chatgpt.com/docs/dots). Separate Work and Codex tasks still use their applicable allowance. |
| Source correction and independent review | Eligible GPT-6.3 Astra in Work or Codex: Standard purchased credits per million tokens are 200 input, 10 cached input and 1000 output. |
| Native draft verification | Supported email plugin or desktop Computer Use. Eligible GPT-6.2 Sol in Codex: Standard purchased credits per million tokens are 50 input, 2.5 cached input and 250 output. Use the actual model and authorized route. |
| Local Qwen 4 35B fixture | Verify runtime identity; measure compute, power, elapsed host time and any provider charges separately. |
| Optional ordinary Voice | Eligible Live 1.2, shared usage may apply. Desktop Voice using purchased credits costs 1.25 credits per connected minute plus eligible task usage. A Dot call is a separate route. |

Check the [credit rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business), [Voice](https://help.openai.com/en/articles/20001274-chatgpt-voice), and [connected app permissions](https://learn.chatgpt.com/docs/dots/computers-and-apps). The actual task duration and cost are unknown. This recipe authorizes no new paid work.

Source writer: OpenAI assistant, exact served variant unavailable. See [Voice guided refinement](VOICE_GUIDED_APP_REFINEMENT.md), [autonomous equivalent](AUTONOMOUS_APP_REFINEMENT.md) and [case register](APP_REFINEMENT_CASES.json).

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: OpenAI assistant; exact served model and worker label unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
