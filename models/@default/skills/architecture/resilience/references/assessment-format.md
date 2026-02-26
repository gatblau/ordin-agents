# Assessment format

The default layout of `resilience-assessment.md`. A brief can replace it.

## Layout

1. **Scope and sources.** What was assessed, the inputs with their versions, and what was recalled with its source.
2. **Summary.** One line per tier: its recovery strategy, its recovery time and recovery point objectives with target identifiers, whether the design meets them, and whether the strategy has been tested.
3. **One section per tier,** highest first, holding:
   - the capabilities and their targets, by identifier;
   - the failure modes, as records in the form `failure-mode-analysis.md` gives;
   - scalability: how the tier grows and what pushes back;
   - the resiliency patterns proposed, each against the failure mode it contains;
   - the recovery strategy, why it was chosen, why each cheaper one falls short, replication and consistency, failover and failback;
   - the test and its frequency;
   - the continuity arrangements and notification duties, with obligation identifiers.
4. **Targets the design cannot meet.** Each with the gap and the options.
5. **Open questions,** each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

## Diagram

When a picture helps, draw the tiers and their two locations as a Mermaid diagram inside the Markdown, for example:

```mermaid
flowchart LR
  subgraph Primary[Primary location]
    A[Ledger service] --> B[(Ledger data)]
  end
  subgraph Second[Second location: warm standby]
    C[Ledger service, scaled down] --> D[(Ledger data replica)]
  end
  B -- synchronous replication --> D
```

The example is an invented ledger. Offer a draw.io file only when the brief asks for one.
