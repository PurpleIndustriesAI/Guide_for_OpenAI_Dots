---
type: guide
title: Check memory before asking again
id: GUIDE48
tags: [memory, context, intake, provenance, missing_fields, continuity, privacy, Qwen4]
status: documented_workflow
---
# Check memory before asking again

I want my Dot to check what I have already told it before asking me to repeat an answer. A useful assistant should recover relevant context from a private profile, prior conversations or the documents I approved, then ask only about a genuine gap. This is especially helpful when a form asks for a contact detail or a previously confirmed relocation or travel preference.

A missing fact is different from a permission to take an action. Reusing a confirmed answer does not authorize an application, purchase, disclosure or other action that requires a separate decision.

## Table of contents

* [Before the first question](#before-the-first-question)
* [Decide whether to ask](#decide-whether-to-ask)
* [Record only the evidence needed](#record-only-the-evidence-needed)
* [Fictional regression exercise](#fictional-regression-exercise)
* [Qwen 4 35B implementation guidance](#qwen-4-35b-implementation-guidance)
* [Contributors and verification](#contributors-and-verification)

## Before the first question

When a request needs action, acknowledge it briefly if necessary, then check context before asking for information. Do not make the first reply a questionnaire for facts you can retrieve.

1. Identify the actual goal, particular field or preference needed, its required audience and whether the answer is essential to the next safe step.
2. Check the latest applicable explicit statement and corrections. Look for the exact field in the confirmed private profile, relevant original conversation, approved document or authorized connected record. Use a remembered summary only to locate the source; do not promote it to verified evidence on its own.
3. Compare scope, source class, confirmation status, observation time, current applicability and any later correction. A preference may have changed or may apply only to one situation. If a source is stale, conflicting or unavailable, try a distinct reasonable authorized lookup before asking.
4. Reuse the verified applicable answer when it is already known and its use is within scope. A new role or form may require a new decision even when the underlying fact is known. Keep facts, preferences, external declarations and authorizations separate.
5. If a required field remains unknown, ask the smallest question that would resolve it. State what is missing, not the whole profile. If a field is optional and does not block the result, omit it and keep working. If a required action needs authorization, ask about that action rather than asking for the known fact again.

Do not guess contact details, legal declarations, medical information, license status, current travel availability or other personal facts from related information. Do not assume that a previous preference constitutes current consent to a different obligation.

## Decide whether to ask

| Current evidence | Next useful action |
| --- | --- |
| Applicable current verified fact, authorization already covers use | Use the fact. Do not ask for it again. |
| Known fact, separate action confirmation required | Ask only for the action confirmation. |
| Relevant authorized lookup has not been attempted | Retrieve the exact source first. |
| Required field missing after reasonable lookup | Ask the one missing question. |
| Conflicting applicable sources | Reconcile exact dates and scope; if still unresolved, ask which value is current. |
| Known but stale or scope specific | Refresh through the supported source; ask only if the gap remains. |
| Required source inaccessible | Explain the exact unavailable route and ask for that source or fact as needed. |
| Optional field missing or unresolved | Leave it blank and continue the rest of the task. |

A stored field is not permission to disclose it. Before an external use, check the intended recipient, exact task and current authorization.

## Record only the evidence needed

For each relevant field keep a private stable ID, source reference, source class, confirmation state, observation time, latest applicable correction, scope and current check time. Record the outcome as use, lookup, omit, ask for missing fact, resolve conflict or confirm action. Keep the actual private value in its authorized store. Do not put personal values, original private conversation links, credentials or screenshots into public examples, technical logs or shared prompts.

If the Dot asks for a value it could already have recovered, record the failure as a context retrieval regression. Note the stage, supported lookup attempted, whether the field was actually known and applicable, expected decision, observed decision, and correction. Test the same type of request again with fictional data before claiming improvement. An instruction or a source test is not proof that a particular live Dot remembered the fact.

## Fictional regression exercise

The [fictional cases](memory_first_intake.example.json) contain only invented field IDs and opaque value references, never real contact or application data. The [decision example](../examples/memory_first_intake.py) shows how a small deterministic helper separates known, missing, stale, conflicted, unavailable and separately authorized fields. Run the [offline regression tests](../tests/test_memory_first_intake.py) using Python. It is a guide example, not an installed memory connector or permission mechanism.

Success means a known applicable field is reused without a question, a genuinely missing required fact creates one precise question, a conflict or stale record is not guessed, and independent work continues. The fixture does not verify any real person or account.

## Qwen 4 35B implementation guidance

Use a short fixed decision table instead of letting the model guess whether it should ask. For each necessary field, retrieve at most the relevant authorized evidence and compare exact scope, status and freshness. Use a deterministic list of supported lookup routes and a private evidence reference; retain unknown rather than filling a gap. Run the decision helper against the fictional cases before using it in a larger harness. Separate fact reuse from authorization, external disclosure and actual form submission. One missing required field should not stop independent work. Verify any saved correction with readback, preserve the exact regression record and test the same failure again.

For the real storage and provenance pattern, see [verified private profile](VERIFIED_PROFILE.md), [context continuity](CONTEXT_CONTINUITY.md) and [autonomous job applications](AUTONOMOUS_JOB_APPLICATIONS.md).

## Contributors and verification

Writing and source example: OpenAI assistant in Astra source role, exact served model unavailable. January 1, 2027 UTC. Offline fictional regression only; no real private profile, application, product memory behavior or native action tested. See [section attribution](SECTION_ATTRIBUTION.json).
