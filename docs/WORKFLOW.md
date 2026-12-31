# One request to verified delivery

Use a Dot as coordinator, Astra or other eligible workers for independent source work, and Codex when implementation or acceptance is beyond the demonstrated capability of simpler tools. Use a public GitHub repository or an authorized workspace and grant only the capability required for the intended job.

## Execution loop

1. Intake: define one outcome, approved scope, acceptance gates, budget, explicit preserved behavior and rollback. Create stable job IDs and tags.
2. Route: direct Dot tools first when supported. Use independent workers only for disjoint scopes, and identify the actual meter before starting. Do not dispatch additional paid tasks silently.
3. Reproduce: capture the failing regression with a synthetic fixture; record the base revision and expected outcome.
4. Implement: assign a single writer for overlapping changes. Commit the smallest useful patch, regression tests and documentation. Pin the candidate revision.
5. Review: use a separate reviewer when practical; inspect the exact diff, security, preserved functionality and acceptance scope. Reject unrelated changes.
6. Test and publish: execute the original regression and relevant existing tests. Confirm the remote revision and artifact digest. Publish or deploy only to the approved destination.
7. Accept: verify actual behavior in the intended environment. A source pass is not a deployment pass. Reconcile a potentially applied effect before retrying.
8. Iterate: send specific observed failures back to the responsible worker, preserve passing results, and repeat within the approved attempt and spending limits. Continue independent work while prerequisites are held.
9. Close: record the terminal evidence, outcome and rollback reference. Stop when done. For remaining work, name the actual blocker, owner and next check.

## GitHub collaboration

Use separate branches for independent changes. Review against the pinned base, keep one active writer per overlapping scope, and require an explicit merge decision. Prefer a connector or deterministic tool over unnecessary agentic calls. GitHub is the collaboration surface, not a billing exemption. Never grant new access, bypass service limits, or publish sensitive content to complete a task.

## Graduated capability benchmarks

Evaluate any alternative worker or model with known answer fixtures: formatting, exact structured output, source edits, tests, truthful abstention, context recall, failure recovery and authorized tool actions. Compare the same requirements and regressions. Begin with five representative tasks over two sessions and repeat each capability before using it routinely. A standalone benchmark is useful; do not claim superiority without matched trials. Human gates and permission denials remain binding.

During scope review and acceptance, reconcile unrequested restrictions and retained boundaries using [limitations and antifeatures](LIMITATIONS.md). See [prompts](PROMPTS.md), [verification](RELIABILITY.md), and [job board](JOB_BOARD.md).

For a long or multi outcome request, first reconcile existing job records and construct the working specification using [request continuity](REQUEST_CONTINUITY.md). Request length is a planning hint, not authority.
