# Runway plan format

The enabler record and the default layout of `runway-plan.md`. A brief can replace either.

## Enabler record

| Field | Content |
|---|---|
| Identifier | `ENB-<NNN>`, never reused, unless the brief gives its own scheme. |
| Name | A short noun phrase. |
| Type | Architecture, infrastructure, compliance or exploration. |
| Planned in | The release or horizon it is built in. |
| Unblocks | The catalogue identifiers it unblocks, each with the release or horizon that entry is in. Never empty. |
| Source | The design section, ADR, constraint, obligation, target or control identifier that calls for it. |
| Why first | One sentence on what cannot be built until it exists. |
| Decision needed | The decision it depends on, if any, with its last responsible moment. |
| Status | `Proposed` until the person who owns the release plan accepts it. |

An enabler planned later than an entry it unblocks is marked "late" in its record and raised as a question.

## Layout of the file

1. **Scope and sources.** The catalogue and its version, the release plan or the default horizons used, the design and ADRs, and what was recalled with its source.
2. **Summary.** A table of releases against enabler counts by type, and the enablers marked late.
3. **One section per release or horizon,** in order: the enablers built in it, what it uses and builds, the runway left, and the decisions whose last responsible moment falls in it.
4. **Extension points,** in the form `extension-points.md` gives.
5. **Open questions,** each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

## Diagram

When a picture helps, show enablers against the releases they unblock as a Mermaid diagram inside the Markdown, for example:

```mermaid
flowchart LR
  subgraph H1
    E2[ENB-002 Order event stream] --> F4[SHOP-ORD-004 Track order status]
    E3[ENB-003 Browser push channel] --> F4
  end
  subgraph H2
    F11[SHOP-ORD-011 Partner order updates]
  end
  E2 --> F11
```

The example is an invented online shop. Offer a draw.io file only when the brief asks for one.
