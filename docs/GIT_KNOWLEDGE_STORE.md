# Git management and a versioned knowledge store

Think of Git as a history of changes to your project, and GitHub as one place to share that history. You can also use a repository as a searchable knowledge library for your AI. Knowing which record is private, which version is current and how to find it makes work easier to recover.

Topic GUIDE33. Public guide source author: Astra, exact served model revision unavailable. References checked January 1, 2027 UTC. This workflow is an independent recommendation, not a built in Dot feature.

## Table of contents

* [Choose the authoritative repository](#choose-the-authoritative-repository)
* [Organize knowledge for people and agents](#organize-knowledge-for-people-and-agents)
* [Repo Clean Protocol before publication](#repo-clean-protocol-before-publication)
* [Check a group of repositories before sharing them](#check-a-group-of-repositories-before-sharing-them)
* [Named workflow: exact Git delivery](#named-workflow-exact-git-delivery)
* [Continuous integration and money](#continuous-integration-and-money)
* [Provenance and depth before parallel work](#provenance-and-depth-before-parallel-work)
* [Contributors and verification](#contributors-and-verification)

## Choose the authoritative repository

| Term | Meaning | When to use |
| --- | --- | --- |
| Git | Local version control with commits, trees, branches and history | Work offline and compare exact revisions |
| GitHub | Website, remote hosting, collaboration, pull requests and optional automation | Share a reviewed repository and verify the published revision |
| `origin` | Conventional Git remote name, configurable and not reserved | Check the actual destination before any push |
| Cursor Origin | Hosted repository service described in the [August 2026 announcement](https://cursor.com/changelog/origin-code-hosting) | For an Origin hosted repo, Origin is authoritative; for a GitHub sync, GitHub remains authoritative |
| Grok Build Origin | Git forge documented in the [current Origin guide](https://docs.grok.com/build/agents-window/origin) | Hosted or mirrored projects, with access subject to product plan and namespace policy |

These names do not establish shared accounts or permissions. Git is usable without GitHub. A GitHub source connector does not establish write access or permission to publish. Cursor announced Origin in early beta for paid plans on August 17, 2026. The current Grok Build documentation lists Premium, Super, Ultra, Teams, Enterprise and certain legacy plans, excluding Free and Plus; verify current entitlement and the actual namespace rather than extrapolating between products.

## Organize knowledge for people and agents

Keep a README with the purpose and start path, a Contents index with stable paths, a machine catalog containing stable IDs, categories, tags, status, source revision, evidence reference and next action, plus a dated decision log. Use a Markdown LLM wiki for conceptual retrieval (such as import into WeKnora when supported), and a mind map for relationships instead of duplicating the underlying data. One authoritative record per job, with generated indexes derived from it. Mark source, test, published, installed and actual acceptance separately. Pin sources, license notices and model attribution. Give each overlapping file set a sole writer; parallelize disjoint scopes after a verified baseline.

Git is a useful versioned knowledge store when the material is modest, text oriented and deliberately reviewed. It is not a substitute for a transaction database, secret vault, high frequency event stream, encrypted document archive or large binary object store. Use a database and appropriate object storage for those workloads; store only suitable references or sanitized summaries in Git. A private repo restricts ordinary access but is not a secret vault. Credentials and personal records belong in an approved local or managed secure store.

## Repo Clean Protocol before publication

Read the public [Repo Clean Protocol](https://github.com/PurpleIndustriesAI/Repo_Clean_Protocol) and its pinned [Git rules](https://github.com/PurpleIndustriesAI/Repo_Clean_Protocol/blob/8c49c451b12a58f1d4cf16d82193378bbae73ba5/docs/GIT_RULES.md). The current guidance separates authority, exact source, identity, privacy, historical coverage, release bytes and provider settings. Its existing scanner and release utilities are source references requiring independent qualification; an exit code alone is not publication approval. Public publication requires the intended destination and audience to be authorized. Verify owner and repository identity, not a similar name.

Create `.gitignore` before staging new source. For example, ignore local configuration, exports and build outputs as appropriate:

```gitignore
.env
.env.local
private/
exports/
dist/
```

Review actual tracked files; ignore rules do not untrack already committed files. Removing a file from a new commit does not remove its prior versions. If a secret may have escaped, stop exposure and revoke or rotate it through the approved provider first. Handle history cleanup as a separate owner approved incident plan, including affected clones, forks, cached views, release assets and other retained copies. Never print or test a suspected credential. [GitHub sensitive data guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) explains the separate history operation and its limits.

## Check a group of repositories before sharing them

If you maintain several projects, start with a list of the repositories changed during your chosen period. Check which are public, then examine the exact changed files, generated outputs and release assets for personal information or credentials. Check the repository security settings and open alerts where you have access. Record what you actually observed.

A prior portfolio review demonstrated that checking each public repository's secret scanning setting and reading the corrected setting back is feasible. A zero open alert count is not a guarantee that all sensitive information has been found. Keep private audit details in the private record. Do not publish secret values, rewrite history or resolve alerts without checking the issue and authorized remedy.

## Named workflow: exact Git delivery

Human operator: choose the repo, approved branch and precise changed paths. First inspect these commands from a clean disposable worktree of the intended repo; do not print a remote URL if it embeds credentials. Replace the fictional paths and branch only after checking the real ones.

```sh
git status --short
git remote -v
git branch --show-current
git rev-parse HEAD
git diff -- docs/README.md tests/test_docs.py
```

Run the actual project tests and privacy checks. Review changes and licenses; a generic scanner is not exhaustive. For an authorized review branch, after confirming the expected base and that the branch does not already exist:

```sh
git switch -c review/documentation
git add -- docs/README.md tests/test_docs.py
git diff --cached --check
git diff --cached
git status --short
git commit -m "Document verified workflow"
git rev-parse HEAD
git rev-parse HEAD^{tree}
```

Compare the exact reviewed tree, parent, author and committer to expectations. Check the destination's visibility, policy, workflow triggers and permissions before publication. If explicitly authorized and the destination is verified:

```sh
git push origin HEAD:refs/heads/review/documentation
git ls-remote origin refs/heads/review/documentation
```

Read back the remote branch, commit, changed bytes and tests. A push acknowledgment is not enough. If the intent is uncertain or the branch changed, stop and reconcile; no force push. For normal rollback after publication, create an independently reviewed revert commit against the current correct branch and verify it through the same gates. A revert is not secret erasure. Preserve unrelated work, and do not reset another writer.

AI instructions for Qwen 4 35B or another qualified worker: one job, exact repo/base/allowed paths, expected output, tests and named acceptance. Use the existing authorized credential helper or connector. Return only the sanitized receipt with commit, tree, exact changed paths, tests, elapsed time, actual model and unverified scope. A failed stage stops that operation; no repeat until original receipt reconciled.

## Continuous integration and money

Recommended for a small knowledge repo with no required automation: consider disabling unnecessary GitHub Actions after review of actual workflow files, required checks, scheduled jobs, release deployment, dependencies and owner policy. This is an optional repository setting, not a universal default. Keep useful security checks, required CI and tests, and use reviewed local or approved CI execution. Read the [Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) and [billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions). Standard hosted runners for public repos are free; private repos have plan based included compute and storage, then applicable charges. Larger runners and retained storage can cost money. Review actual billing and notification settings separately; email noise is not a per notification Actions charge.

Git itself is free software. Hosting, model usage, runner time, storage and third party services are distinct costs. Follow [measured usage](USAGE_BENCHMARK.md) instead of assuming zero cost. This source guide did not change a repository setting, run paid CI or publish a branch.

## Provenance and depth before parallel work

Lauren Tan's [pstack README](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/README.md) and [guide](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/docs/guide/README.md) describe model selection, task appropriate playbooks, verification and parallelism earned through rigorous individual work. This guide borrows concepts, not plugin source or automatic permission. Our adapted sequence uses Dot coordination, Astra source and independent review, Codex for necessary native work, and Qwen only for demonstrated routine operations. Unlike a universal autonomous merge setting, actual publication remains within the verified owner and repository scope. Establish one reliable task first; use separate workers and worktrees only for independent changes, then review the composed result.

See [developer playbook](DEVELOPER_PLAYBOOK.md), [workflow](WORKFLOW.md), [recursive harness improvement](AUTOMATION_BOT_CASE_STUDY.md), [source register](SOURCES.md) and [machine catalog](../catalog.json).

For reusable Git hosted project instructions, see [Project instruction packs](PROJECT_INSTRUCTION_PACKS.md). Keep active pointers, revisions, retirement conditions and task scope indexed.

## Contributors and verification

Opening and latest wording: Orion, OpenAI assistant; exact served model unavailable. Earlier technical body: Astra source worker; exact served model unavailable. Detailed section attribution is recorded in the [attribution index](SECTION_ATTRIBUTION.json).

Section specific contributions: Check a group of repositories before sharing them (Orion, OpenAI assistant; exact served model unavailable).
