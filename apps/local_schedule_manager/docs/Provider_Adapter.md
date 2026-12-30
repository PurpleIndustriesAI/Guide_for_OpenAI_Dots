# Supported provider adapter contract

State: not connected. Current standalone runtime has no credentials, token storage, network client, ChatGPT input automation or provider registration call. Local receipts remain explicitly local.

1. Local user chooses the exact task, title, time and recurrence. `provider_plan` returns owner task text and a proposed VEVENT with DTSTART in UTC and optional fixed UTC interval. This is a manual draft, not provider registration. The owner reviews it and may use official Scheduled tasks, where supported.
2. A future native connector must expose its own supported create, inspect, pause/resume and cancel operations with current authorized caller, account/workspace, provider capability, allowed cadence and task-specific consent. Local device or application access is a separate authority. Do not infer schedule creation capability from a status tool, general screen access, plan translator or existing session.
3. Map local ID and immutable schedule/prompt revision digest to the provider's actual task ID and exact provider revision. A registration plan is not a receipt. Persist an intent before a single authorized mutation, then read back actual provider task ID, exact schedule and state. Any timeout or ambiguous result remains unknown and requires readback before any retry. No local event permits new external submission. No generic message or arbitrary tool execution interface.
4. Separate service task registration from actual task runs. Record provider-issued run/event ID, task ID, observed timestamp, status, exact returned receipt and independent evidence as applicable. Never relabel a local acknowledgement as provider completion. Provider-level pause/cancel requires normal confirmed provider operation; toggling the local status does not cancel hosted schedules.
5. Respect official schedule, usage, account, permissions, safety and rate limits. If supported authenticated provider create is absent, show unavailable and offer manual review of the draft. No alternate private endpoint, simulated user action, quota workaround or secret capture.

Possible adapter interface (proposed, not implemented):
- `capability()`: verified current provider and authenticated scope, allowed service operations, timing/cadence restrictions, availability.
- `prepare_registration(local_plan, owner_consent)`: exact immutable scoped request, user-visible approval; no effects.
- `register_once(intent_id, verified_request)`: one supported provider mutation, unknown on ambiguous result.
- `read_registration(provider_task_id)`: authoritative current provider revision and schedule, no replay.
- `read_runs(provider_task_id)`: supported run receipts, scoped summary only.

No automatic registration, remote delivery, reconciliation authority or native integration is shipped. A separate independent review and intended-device validation are required for a configured adapter.
