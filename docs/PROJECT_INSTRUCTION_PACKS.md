---
type: guide
title: Project instruction packs and agent scaffolding
tags: [instructions, git, agent_scaffolding, pstack, qwen, context, maintenance]
status: documented_workflow
---
# Project instruction packs and agent scaffolding

If you tell an AI how to work on one particular project, you do not want that temporary advice to become a rule for every other project. A versioned instruction pack lets you switch between projects while preserving the instructions that belong to each one.

Checked January 1, 2027 at 05:59 UTC. Product interfaces, instruction scope and costs can change.

## Table of contents

* [Why this matters](#why-this-matters)
* [A concrete example from Lauren Tan](#a-concrete-example-from-lauren-tan)
* [Select the right layer](#select-the-right-layer)
* [Create a reusable pack](#create-a-reusable-pack)
* [Named workflow: Swap Project Instructions](#named-workflow-swap-project-instructions)
* [Cost and evidence](#cost-and-evidence)
* [Contributors and verification](#contributors-and-verification)

## Why this matters

Instructions that look like permanent rules may only describe one release, one failing tool or one project's current design. Keep temporary operating context in the agent's active instructions rather than scattering it through application code. Store reusable versions in Git so that a human or an agent can select the appropriate pack for a particular task, restore the previous one and audit stale guidance.

Lauren Tan, also known as Poteto, publishes [pstack](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/README.md). Her [public guide](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/docs/guide/README.md) describes specialized workflows and the value of rigorous individual execution before parallel work. The [comment review workflow](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) explicitly limits review to selected files or diffs and distinguishes unnecessary constraint comments from justified exceptions. It recommends resolving root causes and proposing executable enforcement for meaningful constraints. It does not require erasing legitimate explanations or widening scope.

Further viewing: [Lauren Tan on agent workflows](https://youtu.be/NjoZoUm85x0) and [Lauren Tan on pstack](https://youtu.be/r5GdlT226hE). The indexed titles were inspected; the video playback and transcripts were not accessed. The advice above is grounded in the published written material. The reusable pack design below is this guide's adaptation, rather than a quotation or claim about every feature of pstack.

## A concrete example from Lauren Tan

The conference organizer's [speaker page](https://ai.engineer/speakers/lauren-tan) describes a real recurring problem: coding agents introduced timers to work around mismatched UI update behavior and explained the workarounds in comments. Other agents copied those examples, and the accumulated timer activity slowed the interface. Tan instead favors architecture and executable checks that catch the same mistake before review. Her talk [All Code Is Slop (Except Mine)](https://youtu.be/O_zcc6Xl12g) includes a chapter at 6:56 about replacing comments with lint rules. The organizer summary and indexed chapter were inspected January 1, 2027 at 06:05 UTC; playback was unavailable.

Apply the lesson to your project: if a workaround is temporary, keep it in the scoped task context with an expiration condition. If repeated mistakes reveal a real invariant, design the code so the correct action is straightforward, and add a precise test or static check. Once the workaround is obsolete, remove its instruction from the active pack after regression verification. The conference example supports reducing stale prose, not deleting every useful explanation.

## Select the right layer

| Layer | Example | Where to keep it |
| --- | --- | --- |
| Durable owner preference | Clear prose, evidence and actual acceptance | Owner managed agent instructions |
| Project requirement | Public examples contain fictional candidate data | Project instruction pack and relevant tests |
| Temporary operating context | A particular UI release has a focus workaround | Dated task pack with a retirement test |
| Durable application invariant | Never mix two users' credential records | Application types, validation and tests |
| Technical rationale | Compatibility constraint explains a nonobvious decision | Decision record, or concise code comment when justified |

A temporary instruction baked into product source can survive after the application pivots and create contradictory behavior. A real application invariant, on the other hand, must not depend entirely on an agent remembering a prompt. Encode it in the appropriate implementation and regression tests. Avoid redundant commentary and keep concise technical rationale where the next maintainer needs it. Do not move required access controls, security behavior or verified product contracts out of code merely to remove comments.

## Create a reusable pack

Use one authorized private repository for owner specific guidance. A public template repository contains only generic examples. Example relative layout:

~~~text
instructions/
  INDEX.md
  catalog.json
  projects/
    example_app/
      current.json
      v1.md
      v2.md
  tasks/
    example_ui_repair.md
  decisions/
    example_scope.md
~~~

Index each pack with stable ID, category, tags, author and model, revision, project, target directory or task, effective date, review date, expiry or retirement condition, approval source, superseded revision, acceptance test and rollback. Record which packs are active and keep a human index and structured catalog synchronized. The current pointer selects a reviewed revision; it does not rewrite history.

Before activation compare the selected pack to the existing project rules and owner instructions. Flag conflicts and stale assumptions. Do not blindly append several packs. The exact method depends on the product: project scoped instructions or a repository AGENTS.md where supported, Cursor project rules where supported, and a Dot's available owner settings or task context. Confirm the actual mechanism and effective scope. Git stores the pack; an agent does not automatically read every file in a repository. Never place credentials or private notes in public packs.

## Named workflow: Swap Project Instructions

Human prompt:

> Activate the approved instruction pack for this project and task. Read the existing instructions, identify conflicts and expired workarounds, select the exact reviewed revision, and report what is active. Run a harmless test to confirm the intended behavior. Restore the previous revision if acceptance fails.

For Qwen 4 35B or another smaller model, give a short ordered checklist with one action per step, expected state, explicit stop conditions and example output. A broad instruction such as “handle all application repairs” is too ambiguous for a worker with limited tool and context reliability.

1. Read the exact task and selected pack from the authorized repository.
2. Verify pack ID, revision, scope, effective date and expected behavior.
3. Read existing applicable instructions and report conflicting requirements. Resolve scope before activation.
4. Apply only the supported configuration at the intended scope. Preserve unrelated settings and required controls.
5. Read the effective settings or loaded context back. Run one harmless fixture, and verify both desired behavior and isolation from unrelated projects.
6. Record receipt, model, product, revision, elapsed time, observed result, costs if available and rollback revision. If the fixture fails, use the normal supported restoration workflow and read back the result.

For the recursive improvement loop, Orion or the chosen Dot coordinates; an eligible Astra worker can author and independently review source changes using separate roles; Codex handles required native installation; a qualified local model exercises the actual fixture. Reproduce the original failure before correcting it. Test the same case afterward and a new unseen case. Record the actual worker and model at each stage. A prompt change is harness refinement, not model weight training. Compare [the harness case study](AUTOMATION_BOT_CASE_STUDY.md) and [workflow](WORKFLOW.md).

## Cost and evidence

Git is free software; hosting, agent allowance, paid tools, compute and local energy are separate. Published US Plus is $20 monthly; Pro 100, 200 and 500 are $100, $200 and $500 monthly as checked January 1, 2027. See [pricing](https://chatgpt.com/pricing/), [rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business) and the [usage benchmark](USAGE_BENCHMARK.md). Do not infer zero incremental usage from a flat displayed meter. This pack design has not yet been executed against a real product; actual activation, timing and usage remain unmeasured. Use ordinary authorized work to gather measurements without unnecessary paid trials.

Source writer: OpenAI assistant, exact served variant unavailable. Primary public pstack sources are linked above.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Orion, OpenAI assistant; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).
