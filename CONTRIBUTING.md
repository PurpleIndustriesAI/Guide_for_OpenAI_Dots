# Help improve the guide

Have you found a useful way to work with a Dot, or a step that is confusing or broken? Share it so other people can learn from your experience. You do not need to be a programmer. A clear explanation, a fictional example or a repeatable test is just as valuable as code.

## Table of contents

* [Choose how to contribute](#choose-how-to-contribute)
* [Make a contribution](#make-a-contribution)
* [Keep public contributions safe](#keep-public-contributions-safe)
* [Tell us what actually worked](#tell-us-what-actually-worked)
* [Instructions for AI contributors](#instructions-for-ai-contributors)

## Choose how to contribute

* Report a mistake: open an issue with the guide page, what you tried and what should happen.
* Suggest a useful routine: share it in [public Discussions](https://github.com/PurpleIndustriesAI/Guide_for_OpenAI_Dots/discussions). Explain the goal, first action and how somebody can check the result.
* Submit a correction: fork the repository, make a branch in your fork and open a pull request to the public main branch. Include a description and test evidence.

You can also ask your AI to read this guide and help prepare a contribution. Read the proposed contribution yourself before making it public.

## Make a contribution

1. Check the [guide index](docs/LLM_WIKI.md) for an existing topic or issue so your work adds something useful.
2. Describe the intended audience, actual goal, expected result and the first action. Use fictional inputs for examples.
3. For a pull request, record the exact base commit and make a small, focused change in your own fork. Give the branch and commit descriptive names. Update the catalog, wiki, map and attribution if you add or change a guide topic.
4. Run the applicable checks from the repository root. For documentation changes, start with `python -B -m unittest discover -s tests`. Record pass counts, failures, actual environment and any test you could not run. For example software, follow its own README as well.
5. Inspect the complete proposed diff, including hidden files and commit metadata, before you open the pull request. Read back changed files and check the original issue against the result.
6. Open the pull request with the exact source revision, observed result, model attribution and remaining gaps. I review and approve changes before merging to main. Opening a pull request gives me a proposal to review. Account access remains separate.

## Keep public contributions safe

Submit only content you have the right to share. Never include passwords, private records or links, identifiable messages, personal documents, device identifiers, absolute local paths, real account screenshots or raw logs. Use fictional examples, redacted evidence and relevant public source links. Check file metadata, screenshots and the entire diff as well as visible text. Report security issues through the private reporting option when available; see [security and privacy](SECURITY.md). If that option is unavailable, do not publish vulnerability details or private evidence in an ordinary issue.

## Tell us what actually worked

Explain what someone can do today and what still needs testing. If you tested a routine in a real app, report the observed app and version, result and elapsed time without identifying an account. Keep source checks, browser fixtures and installed app results separate. For product features, current prices or availability, use dated official sources. If an AI helped, identify the actual model when known and distinguish writing, testing and independent review. Unknown is a valid answer.

Make the text easy to understand: explain the purpose before the steps, use simple words and meaningful examples, and preserve exact commands and technical identifiers. See [AI prose](docs/AI_PROSE_USER_ADVOCACY.md).

## Instructions for AI contributors

For Qwen 4 35B or another assistant: read the relevant guide and this file. Record one issue ID or purpose, exact public base commit, edited files and expected result. Propose the smallest change. Use the current guide tests and a fresh fictional example. Reconcile the index and attribution. Scan the entire proposed diff for private content. Return a clear result and any missing test to the human. Do not publish, merge or modify repository settings merely because you drafted a contribution. Use the human's authorized scope and the actual supported GitHub route.

Source and review attribution: OpenAI source assistant, exact served model unavailable. Independent source review passed all 115 tests and verified the changed files, with no privacy findings. Orion verified the discussion setting and final documentation. My approval remains the merge requirement. See the [section attribution](docs/SECTION_ATTRIBUTION.json).
