# Delivery and scheduling map

```mermaid
flowchart TD
 A[Authorized goal] --> N[Reconcile request with existing jobs]
 N --> B[One job record]
 B --> C[Direct supported work or bounded delegation]
 B --> D[Verified scheduled check]
 B --> L[Private calendar view]
 L --> M[Schedule and deadline display only]
 M --> B
 D --> E[Original attempt and receipt readback]
 C --> E
 E --> F{Actual evidence}
 F -->|Verified| G[Record stage and notify meaningful change]
 F -->|Unknown effect| H[Hold and reconcile]
 F -->|Ready independent task| I[Advance within budget]
 I --> E
 G --> J[Complete or next verified step]
 H --> J
 J --> K[Stop or confirm next supported check]
```

Read [scheduling](SCHEDULING.md), [workflow](WORKFLOW.md), [reliability](RELIABILITY.md), and [knowledge index](LLM_WIKI.md). The diagram is a documentation pattern, not a running service.

See [private project calendar](PROJECT_CALENDAR.md) for owner scoped read only projection.

See [request continuity](REQUEST_CONTINUITY.md) for deduplication and illustrative recurring job reviews.
