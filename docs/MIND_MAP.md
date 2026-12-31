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

## Choose a route

```mermaid
flowchart TD
  A[Goal] --> B{Needed context}
  B -->|Public or supplied| C[Direct research]
  B -->|Connected source| D[Scoped app permission]
  B -->|Local state| E[Authorized computer task]
  C --> F[Result and evidence]
  D --> F
  E --> F
  F --> G{Verified?}
  G -->|Yes| H[Close]
  G -->|Missing evidence| I[Check original task]
  I --> F
```

Read [getting started](GETTING_STARTED.md), [computers and permissions](COMPUTERS_AND_PERMISSIONS.md) and [troubleshooting](TROUBLESHOOTING.md).

## Material behavior and limitations

Requested outcome → observed restriction → classify → correct avoidable behavior or retain necessary boundary → disclose with accessible text and stable ID → verify actual target behavior. See [limitations and antifeatures](LIMITATIONS.md).

## Offline setup companion

[Offline setup companion](SETUP_RELEASE.md) connects platform and account role, official setup, first task draft, local schedule draft and actual acceptance.

## Companion release evidence

```mermaid
flowchart TD
 A[Public release approved] --> B[Exact package and signature evidence]
 B --> C[Compatible host and actual target acceptance]
 C --> D[Public compatibility checkpoint]
 D --> E[Owner controlled update and readback]
 E --> F[Keep result or documented recovery]
 B -->|Evidence missing| G[No public package listed]
```

Read [Dots Access compatibility](DOTS_ACCESS.md). The map describes a release checklist, not an updater.


## Computer connection recovery

```mermaid
flowchart TD
 R[Dot access unavailable] --> H{Exact computer verified?}
 H -->|No| U[Owner checks computer]
 H -->|Yes| A{Intended app and owner consent confirmed?}
 A -->|No| U
 A -->|Yes| X[Graceful exit and verify full exit]
 X -->|Unknown| U
 X -->|Verified| T{Current launcher hit verified?}
 T -->|Conflicting| U
 T -->|Verified| O[One approved reopen attempt]
 O --> P{Intended app instance verified?}
 P -->|No| S
 P -->|Yes| C{Existing Dot connection restored?}
 C -->|No| S[Stop and report exact connection stage]
 C -->|Yes| V[Harmless scoped read]
 V -->|Verified| J[Resume original job after reconciliation]
 V -->|Unknown| S
```

Read [computer connection recovery](COMPUTER_CONNECTION_RECOVERY.md). This is a checklist, not automatic remote control.
