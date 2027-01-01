---
type: guide
title: YouTube playback acceptance battery
tags: [youtube, computer_use, deterministic_fixture, qwen, native_acceptance, cost]
status: proposed_battery
---
# YouTube playback acceptance battery

You can test whether your AI understands a media player by comparing what it sees with what you see. Choose a familiar artist and check song titles, official channels and order. Use a permitted playback fixture to test whether the controls work before trusting the agent with more complicated computer tasks.

**Use case YT01.** This proposed test battery illustrates how a Dot can qualify an agent to read and control a media player safely. No real YouTube playback, external account interaction or native test was performed for this guide.

Official product sources and player documentation checked January 1, 2027 at 05:41 UTC. Recheck availability, account, app version, selected target and permissions before execution.

## Table of contents

* [Immediate user prompt](#immediate-user-prompt)
* [Setup and route](#setup-and-route)
* [Artist video identity and human validation](#artist-video-identity-and-human-validation)
* [Exact test sequence](#exact-test-sequence)
* [Qwen instructions](#qwen-instructions)
* [Products, models and cost](#products-models-and-cost)
* [Contributors and verification](#contributors-and-verification)

## Immediate user prompt

> Qualify the automation bot for player read, Play and Pause using a fictional local fixture first. Test the approved browser tab only when I authorize it. Report exact expected and observed player states and do not replay an uncertain effect.

Your role: choose the harmless fixture, authorized player and allowed actions. Expected result: every requested test has a state receipt, wrong targets remain unchanged and unsupported effects are held.

## Setup and route

Build a fictional local player fixture with a state oracle and no external media. Test the read and button logic first. Then, only with the user's authorization, use a single designated browser tab or a test player displaying an owner supplied or appropriately licensed benign clip. Do not embed or extract protected music or video. This is a user requested functional playback test, not repeated views, engagement manipulation, an account automation or a load test.

For a player you own, the public [YouTube IFrame Player API](https://developers.google.com/youtube/iframe_api_reference) documents playback methods and state events. Respect [player requirements](https://developers.google.com/youtube/terms/required-minimum-functionality), ordinary controls, autoplay restrictions and player visibility. The API for an embedded player is not a generic remote control for unrelated website tabs. For a designated interactive YouTube page, use only the supported browser or Computer Use route and existing authorized session if required. Prefer a direct documented API if the application owns the player; do not improvise hidden or private endpoints.

## Artist video identity and human validation

Choose an artist familiar to the user and a small ordered list of official music video page titles. Use fictional identifiers Artist A and Video A1 through A3 in public records. The owner supplies the actual links privately, checks the expected titles and channels, and chooses the authorized test content. For public music video pages use visible metadata to validate selection, ordering and identity without fetching protected music. Perform playback state tests with owner supplied media or an appropriately licensed fixture. The user can independently verify their own playback. Do not capture, reproduce or embed copyrighted audio.

For each selected page, record the expected artist, exact title, channel, visible player identity, order, and the actual observed metadata. Confirm the intended player before every action. For an authorized fixture, record initial and final play or pause state and position, then compare against the independent oracle. Test the same ordered set before and after a correction. This makes incorrect selection, skipped items and wrong player effects visible to the human tester.

## Exact test sequence

| ID | Action and independent acceptance |
| --- | --- |
| YT01A | Read target tab, player title and current playback state. No write or playback. |
| YT01B | In local fixture, click Play once. Oracle must change from paused to playing; verify target remains the same. |
| YT01C | Pause once. Oracle must become paused; independently observe time stops advancing. |
| YT01D | When explicitly authorized, seek to a bounded in range test position; compare expected position with a documented timeout and tolerance. |
| YT01E | Test wrong target, missing player, blocked autoplay and revoked permission. No effect on another tab; report last verified state. |
| YT01F | Simulate timeout or uncertain effect. Reconcile the observed player state before any new action; the other tab and unrelated controls remain unchanged. |
| YT01G | Restore the initial play or pause state when authorized and safely verifiable. Return the exact final state and whether restoration was necessary. |

The fixture uses a deterministic state list, a clock and an effect counter. Use a fake player, not an actual video, for repeated source regression tests. For an authorized real playback run, observe the actual before and after state through the supported interface and capture state event or accessible control evidence. One actor controls the tab. If a browser blocks scripted playback, report the event and respect the ordinary user gesture workflow. Never bypass restrictions, repeatedly replay to generate views, change likes or subscriptions, publish comments, or read unrelated account history.

## Qwen instructions

~~~text
Perform only the specified test ID in the authorized target tab.
Read the player identity and exact initial state first.
If this is a read test, do not click anything.
For an authorized effect, use the normal visible control once.
Read the same player state and the independent expected result.
If the tab changed, permission failed or the result is unknown,
stop and report the last verified state. Do not repeat the effect.
Return test ID, observed state, expected state, effect count and receipt.
~~~

Run the same original failing fixture after each correction and a separate unseen state case. No live player operation is accepted from a fictional test. If the owner wants to refine the player while speaking, use [Voice guided app refinement](VOICE_GUIDED_APP_REFINEMENT.md) or the [autonomous loop](AUTONOMOUS_APP_REFINEMENT.md).

## Products, models and cost

Published US monthly plans checked January 1, 2027: Plus $20 and Pro 100, Pro 200, Pro 500 at $100, $200, $500. [Pricing](https://chatgpt.com/pricing/), [Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers).

* Direct Dot coordination: exact model if shown. Pro and Business Premium conversations follow the published [Dot usage policy](https://learn.chatgpt.com/docs/dots); separate ChatGPT or Codex tasks use their applicable allowance.
* Computer Use: GPT-6.3 Astra where available, or the actual approved model selected on the device. Standard purchased credit prices per million tokens: 200 input, 10 cached input, 1000 output for GPT-6.3 Astra. GPT-6.2 Sol native Codex at Standard is 50 input, 2.5 cached input, 250 output. Agent and separate task usage may count.
* Local fixture: Qwen 4 35B if qualified, exact runtime identity and local hardware cost are separate. No charge estimate without measured runtime, compute or provider prices.
* Optional ordinary Voice: eligible Live 1.2, shared usage may apply, and desktop Voice using eligible purchased credits costs 1.25 credits per connected minute. A Dot call is a distinct route.

See [rate card](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-for-plus-pro-and-business), [Voice limits](https://help.openai.com/en/articles/20001274-chatgpt-voice), and [Computer Use](https://learn.chatgpt.com/docs/computer-use). Check current account limits and spending controls. All YT01 test counts, elapsed values and actual costs remain unmeasured. No additional paid work is authorized by this procedure.

Source writer: OpenAI assistant, exact served variant unavailable. This is an instructional test design only.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: OpenAI assistant; exact served model and worker label unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Section specific contributions: Artist video identity and human validation (Orion, OpenAI assistant; exact served model unavailable).
