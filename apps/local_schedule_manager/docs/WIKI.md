# Local scheduling knowledge index

- Schedule: one-time IANA wall time or explicitly fixed UTC interval.
- Time: exact DST fold/gap resolution; checked UTC seconds and typed extreme-time validation.
- State: active, paused, expired_paused, cancelled; independent pending/reviewing/reviewed_local/uncertain/cancelled occurrence states.
- Identity: stable task UUID, deterministic occurrence digest, exact local attempt and receipt, transaction-bound advancement.
- Privacy: user authored text in local owner database; no network, credential or private route access.
- Provider: official supported Scheduled tasks only; local draft is not a registration or delivered run.
- Evidence: deterministic tests and CLI source receipt; graphical and provider native acceptance pending.

Simulation: GUIDE37. One selected event consumes a pending card atomically. The digest binds text without exposing it. A previous simulation receipt can be read again; ordinary review, changed message or uncertain custody cannot become simulated success. External registration and delivery remain separate.
