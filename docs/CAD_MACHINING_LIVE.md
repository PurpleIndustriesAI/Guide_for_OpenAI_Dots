---
type: guide
title: Design a part with AI and review it together
id: GUIDE46
category: Development
tags: [cad, machining, 3d_modeling, voice, cursor_context, parametric, sketch, geometry_validation, step, stl, 3mf, qwen, acceptance, guided_help]
status: documented_workflow_and_arithmetic_fixture
---
# Design a part with AI and review it together

Imagine drawing a small plate in a CAD program and telling your AI, “Move this hole a little to the right,” or “Change this corner to 30 degrees.” You can talk through the design while you work and ask the AI to make or explain each change. It is most useful when both of you can identify the same part and agree on its dimensions.

CAD means computer aided design. A parametric model stores the values and relationships that define a part, such as the width, hole diameter and corner angle. You can change one value and let the program recalculate the shape. Keep that editable design, even if you also need a picture or a file for another program.

## Table of contents

* [Work through each step together](#work-through-each-step-together)
* [Choose a tool](#choose-a-tool)
* [Show the AI exactly what you mean](#show-the-ai-exactly-what-you-mean)
* [Try a simple plate together](#try-a-simple-plate-together)
* [Check the solid, not just its appearance](#check-the-solid-not-just-its-appearance)
* [Save an editable design and exchange files](#save-an-editable-design-and-exchange-files)
* [Copy this prompt into your AI chat](#copy-this-prompt-into-your-ai-chat)
* [Models, access and cost](#models-access-and-cost)
* [Instructions for the AI and Qwen 4 35B](#instructions-for-the-ai-and-qwen-4-35b)

## Work through each step together

You do not need to know CAD before you start. At any stage, ask the AI to explain what a term means, tell you what to click next, walk through a sketch or help you fix an error. If you have not installed a CAD program, ask for help choosing and setting one up first. If you are asked to connect an app or approve access, ask what that permission allows before you decide.

> I am new to CAD. Walk me through this guide one step at a time. Explain the tools and what I should see, and help me if my screen or result is different. Let me review each change before moving on.

You can follow the directions yourself or let the AI help through an available and approved interface. If it cannot see the app, tell it what is on screen or share a relevant screenshot with private information hidden. See [setting up your AI](GETTING_STARTED.md#ask-the-ai-to-guide-you) and [getting help when something goes wrong](TROUBLESHOOTING.md#ask-the-ai-to-help-you-troubleshoot).

## Choose a tool

| Your goal | Tool to consider |
| --- | --- |
| Create and revise an accurate solid model | FreeCAD or Autodesk Fusion, using an editable sketch and features |
| Exchange precise CAD geometry | STEP export and an independent CAD import |
| Prepare a mesh for a 3D printing workflow | STL or 3MF export, with a mesh check and unit verification |
| Show what a design might look like | A CAD render or separate visual mockup |
| Ask the AI to interact with the actual design | Approved Computer Use or a documented CAD integration |

[FreeCAD](https://www.freecad.org/features/) documents its parametric geometry, undo history and file formats. [Fusion](https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/TPD-SUPPORTED-FILE-FORMATS.htm) publishes its file support and licensing conditions. Exact features, export options and model availability vary. Use the tool you already have and know, and check the actual project requirements.

If you are unsure which program to choose, ask the AI to compare your options for this part, help you install the one you choose and explain how to open a new design.

## Show the AI exactly what you mean

1. Open a test design or working copy in your selected CAD program. Keep the original intact.
2. In ChatGPT or your Dot, tell the AI which program, design and task you want. Use voice or text. If you want it to operate the actual CAD window, enable supported Computer Use on the desktop or give it a scoped existing CAD integration.
3. When you point at an object, name it if possible. Select the face, edge, sketch line or feature in CAD. Say whether you mean the top view, an isometric view or a sketch on a particular plane. A workplane is the coordinate plane used to draw geometry.
4. Ask the AI to read back the selected object, actual coordinates or feature identity, current dimension or angle and intended value. The CAD selection and measurements are the source of geometry identity. A cursor point is an aid to discussion, not proof of which geometry is selected.
5. Agree on the intended change. Give the AI control through the supported interface only when ready. On Windows, avoid competing mouse and keyboard input during Computer Use. Pause or take control before pointing or changing the view yourself, then return control when supported.
6. After the change, inspect the new dimensions and the view together. If something is wrong, undo or restore the prior version. Continue one change at a time.

A voice conversation can carry your explanation and feedback. Do not assume the call, cursor or screen is automatically shared with an acting task. If the current AI sees only an attached image or text, use the image as a reference and identify the CAD object explicitly. A screenshot pixel coordinate can change when you zoom, pan, rotate or resize the window; it is not a model coordinate in millimeters.

Official [Computer Use setup](https://learn.chatgpt.com/docs/computer-use), [connect a computer](https://learn.chatgpt.com/docs/dots/computers-and-apps) and [message or call your Dot](https://learn.chatgpt.com/docs/dots/channels) describe supported surfaces and access. See [voice guided app refinement](VOICE_GUIDED_APP_REFINEMENT.md) for a related feedback workflow.

If you are not sure how to select a sketch, face or line, ask the AI to walk you through the selection in the program you are using.

## Try a simple plate together

This fictional teaching part is a flat practice plate, not a structural, vehicle, machine safety or other critical component. It demonstrates how to make and revise an editable CAD shape. No machine operation is part of the exercise.

1. Start a sketch on the XY workplane. Use millimeters. Place the origin at the lower left corner of the plate. Draw a closed outline with the overall width 60 mm and height 40 mm.
2. Trim the upper right corner with a diagonal line from the right edge at (60, 30) to the top edge at (50, 40). Keep the 10 mm vertical offset and the initial acute angle of 45 degrees to the horizontal top edge as driving constraints. Constrain the rest of the outline using the dimensions and relationships that define it, avoiding redundant constraints.
3. Add two circular through holes, each with diameter 6 mm. Their centers in the XY coordinate system are (15, 20) and (45, 20). Constrain their positions and diameters.
4. Extrude the closed plate profile to a thickness of 6 mm in the positive Z direction. The holes remain open through the thickness. Recompute the part and inspect the resulting single solid.
5. Edit only the corner angle from 45 to 30 degrees. Keep the other dimensions unchanged. With the same vertical offset, the new top edge intersection should be about (42.6795, 40). The lower right intersection remains (60, 30). Check the actual sketch dimension and body after recalculation. Some tools display the supplementary angle depending on which line direction you select. The equivalent interior corner angles are 135 and 150 degrees. Confirm the endpoints and acute angle rather than relying on the label alone.
6. Undo the angle change and confirm the original 45 degree geometry returns. Apply the 30 degree change again and save a new editable version suitable for review.

Ask the AI to guide you through each numbered step, explain what the sketch should look like, and help you check or correct it before moving to the next step.

In Fusion, the Design sketch environment includes a Sketch Dimension command for length, diameter and angle. Edit an existing driving dimension to change the geometry. In FreeCAD, use its parametric sketch and solid feature workflow. Confirm the actual tool version and controls rather than assuming both interfaces use the same menu.

The [Fusion sketch dimension guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-DIMENSIONS.htm) documents dimension selection and editing. The [arithmetic fixture](CAD_PLATE_FIXTURE.json) provides independent numerical checks for the example. These are proposed geometry checks and tested arithmetic, not a CAD file produced or physically machined.

![Illustrated plate before and after the corner angle change](CAD_PLATE_PREVIEW.svg)

This drawing illustrates the expected geometry. Use the editable CAD model for actual dimension checks.

## Check the solid, not just its appearance

A render can look correct while dimensions are wrong. A solid CAD model defines surfaces and their relationships; a mesh represents the surface with triangles. An image is a visual result and has no measurable CAD topology of its own. Keep the three distinct.

| Check | Expected for the fictional example |
| --- | --- |
| Units and overall size | Millimeters, 60 × 40 × 6 |
| Body | One valid solid, without geometry errors |
| Holes | Two, diameter 6 mm, at the specified centers, open through thickness |
| Angle | Actual 45 degrees before, 30 degrees after |
| Other geometry | Original hole centers, diameters, width, height and thickness unchanged |
| Undo and return | Original dimensions and geometry restored; second edit reproduces the expected result |
| Independent measurement | Lengths and angles agree with the fixture within the illustrative numerical check tolerance |

The fixture length tolerance is 0.01 mm, angle tolerance 0.01 degrees and volume check tolerance 0.1 cubic mm. Those are numerical acceptance values for this virtual exercise, not manufacturing tolerances. A real drawing needs purpose, material, actual manufacturing tolerance, finish, fit and inspection requirements chosen by the responsible person.

If a measurement is different from the table, ask the AI to help you find out why and check the corrected model with you.

## Save an editable design and exchange files

* Save the native design with its feature history, sketch and dimensions. This is the version you can continue editing.
* Export STEP for exchanging solid CAD geometry. Reopen it separately and measure its units, dimensions, solid count and key features. The export may not preserve the native edit history.
* Export STL or 3MF when a mesh is needed. Select the intended body, export with recorded resolution and units, then reopen and check the size, mesh integrity and hole geometry. STL needs an explicit unit convention with the receiving program. 3MF has a defined model unit, but the recipient must still interpret it correctly.
* Save a review image separately, with the angle and measurement table if helpful. Keep a clear distinction between the rendered preview, validated model and exchanged geometry.

Official sources: [Fusion export designs](https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-EXPORT-DESIGN.htm), [Fusion mesh export](https://help.autodesk.com/cloudhelp/ENU/Fusion-Mesh/files/MESH-EXPORT-TOOLS.htm), and the [3MF specification](https://3mf.io/spec/).

For a machining discussion, the validated design and drawing can become inputs to a separate review of process, materials, fixture clearance, inspection and machine capability. A responsible qualified operator must approve any actual manufacturing setup. CAD checks alone do not certify that a part can be machined or is safe for use. Do not interpret this practice exercise as authorization to run machinery.

If you do not know which file format to choose or how to export it, ask the AI to explain the options, guide you through saving the file and help you reopen it to check the result.

## Copy this prompt into your AI chat

> Help me design a small practice plate in the CAD program I choose. Walk me through any setup or unfamiliar step, explain each tool and approval, and help me troubleshoot if the result is different. I may point at geometry while explaining what I want. If you can use the actual CAD app, read back the active design, selected feature, workplane, coordinate system, units and current dimension before changing it. If you cannot observe the selection, ask me to select or name it. Make one reversible change at a time and show the result. Use an editable sketch with the values in the guide. Change the corner angle to 30 degrees, verify all unchanged dimensions, undo once, then apply the same change again. Save the editable design and any supported exchange files I request. Reopen each actual file and check the geometry. Keep the original intact. Record model, tool, measurements, timing and costs. No upload, machine connection or manufacturing operation is included.

## Models, access and cost

Your Dot can coordinate the task, keep the design decisions and check the result. A capable available model such as GPT 6.3 Astra may help with a difficult visual or geometric problem; an available Sol model or a qualified local worker may help with routine scripted checks. Treat model and effort as preferences until actual selection is observed. Use a structured CAD API or an existing verified macro route when it is more precise than clicking. Never assume a plugin, cursor sharing or a live app is available merely because its name appears in a plan.

Direct Dot work, separate ChatGPT or Codex tasks, local compute, CAD licenses and third party services may have different usage and costs. Check the actual tool and plan, then record observed usage separately. See [model routing](MODEL_ROUTING.md) and [cost guidance](COST_MINIMIZATION.md). No CAD app session, paid trial, native file export or manufacturing acceptance was run for this chapter.

Keep design drawings, real client work, screenshots and account details private. Share only selected material with authorized tools. Public examples should be fictional and free of identifiable designs and licensing information.

If you are unsure about access, model choice, cost or an unfamiliar approval, ask the AI to explain what is available and what the choice would allow. You can proceed manually while checking the design if an acting interface is unavailable.

## Instructions for the AI and Qwen 4 35B

Explain each stage in plain language when the person asks. Show the available tool or manual step, the expected result and how to check it. Preserve the person's decision on permissions and keep actual machine operation separate from this practice exercise.

Record one job, selected CAD application and version, model and effort if observed, actual execution route, target document and revision, allowed write scope, units, workplane and origin, coordinate convention, geometry identity, current and expected value, stop condition, and budget.

1. Read the active document, selected geometry and measured dimension through the documented CAD interface. If missing or ambiguous, ask for explicit selection or a stable feature identifier. Recheck identity after any document, viewport, selection or model revision change.
2. Establish a known version and one writer. Read all required parameters and create a checkpoint in the authorized project. A proposed image, cursor coordinate, model statement or file name alone is not evidence of geometry.
3. Apply exactly one approved driving parameter change through the selected CAD interface. Recompute, then read the actual resulting dimension, topology, body count and errors. Hold on inconsistent constraints or changed identity.
4. Verify the independent numerical fixture and unchanged features. If the change fails, undo the exact action or restore the known version and read it back before a retry. Do not replay an uncertain mutation.
5. Save only the authorized editable source and requested exports. Read back size, hashes and actual destination. Reopen each requested exchange file in a suitable tool and compare units, bounds, hole geometry and solid or mesh validity as appropriate. Keep export failures and unsupported formats explicit.
6. Return the job ID, input and output revision, observed model and tool version, actual selected features, before and after measurements, undo evidence, source and export hashes, positive and negative checks, timing basis, observed cost or unknown, remaining gap and next action. Never mark a visual preview as a validated CAD model or a virtual check as a manufactured part.

Source author: OpenAI source assistant, exact served model unavailable. Official source check January 1, 2027 UTC. Fictional arithmetic fixture and documentation checks only. [Section attribution](SECTION_ATTRIBUTION.json).
