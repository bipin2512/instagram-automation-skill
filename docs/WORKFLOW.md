# Workflow / काम कैसे होता है

```mermaid
flowchart TD
 A[Professional Instagram account] --> B[Authorize official Meta app]
 B --> C[Save token and ID in GitHub Secrets]
 C --> D[Verify account and quota]
 D --> E{Verification passes?}
 E -->|No| F[Read error and fix settings]
 F --> D
 E -->|Yes| G[Prepare original media and approve queue]
 G --> H[Preview next item]
 H --> I{Owner enables live publishing?}
 I -->|No| H
 I -->|Yes| J[Manual live test or scheduled run]
 J --> K[Create media container and poll status]
 K --> L[Commit pending ledger]
 L --> M[Publish through Meta API]
 M --> N[Commit published media ID]
 N --> O[Check visible post and analytics]
 O --> G
```

```mermaid
flowchart TD
 A[Post missing] --> B{Workflow failed?}
 B -->|Yes| C[Read exact Meta code or Git error]
 B -->|No| D{Live enabled and approved item exists?}
 D -->|No| E[Review settings and queue]
 D -->|Yes| F[Check ledger and Instagram]
 F --> G{Pending publish?}
 G -->|Yes| H[Reconcile manually before retry]
 G -->|No| I[Inspect logs and media ID]
```

GitHub renders these Mermaid charts in Markdown. Live verification and publication are separate milestones.
