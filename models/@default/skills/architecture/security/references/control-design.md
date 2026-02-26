# Control design

How each control is designed, recorded and traced, and the layout of `security-architecture.md`.

## Stances to design from

- **Security by design.** Controls are part of the structure, placed at zones and boundaries, and are not added after the design is settled.
- **Zero trust.** No request is trusted for where it comes from. Every call across a boundary is authenticated, authorised and checked, every time, with the least access it needs.
- **Defence in depth.** A requirement that guards against a serious threat is met by more than one control, so the failure of one does not expose the asset.
- **Least privilege.** Every person, service and AI agent gets only the access its task needs, for only as long as it needs it.

## Control record

| Field | Content |
|---|---|
| Identifier | `CTL-<NNN>`, never reused, unless the brief gives its own scheme. |
| Name | A short noun phrase. |
| Kind | Preventive, detective or corrective. |
| Placement | The zone, the boundary or the component it sits on, with the design section. |
| Description | What the control does, in one to three sentences. |
| Meets requirement | The security requirement identifiers it meets. Never empty. |
| Addresses threat | The threat identifiers those requirements treat. "Not given" only when the inputs hold no threat model. |
| Principles and constraints | The identifiers it serves or touches, and any conflict. |
| Frameworks | The framework identifiers it maps to, when the brief names frameworks. |
| Verified by | How it will be shown to work: the requirement's verification method, and a `secscan` reference where a code check applies. |
| Status | `Proposed` until the design's owner takes it into the design. |

## Gap list

One row per security requirement that no control meets: the requirement identifier, the threat it treats, and the reason (no design element to place a control on, a conflicting constraint, a decision still open). Every requirement in the inputs appears either in a control's "Meets requirement" field or here. A count of requirements, controls and gaps closes the list.

## Layout of the file

1. **Scope and sources.** The threat model and the architecture version it covers, the requirements, the design version, and what was recalled with its source.
2. **Zones and boundaries.** The zone model as the risk manager gave it, each component's zone, and a Mermaid diagram of zones, components and the flows across boundaries.
3. **Draft ADR** adopting the zone model, in the design template's shape, decision open.
4. **Controls,** grouped by zone or boundary, as records.
5. **Traceability matrix.** Requirement against control and threat, so a reader can check coverage at a glance.
6. **Gap list.**
7. **Framework mapping,** when the brief names frameworks.
8. **Open questions.**

## Diagram

```mermaid
flowchart LR
  subgraph Internet
    U[Customer]
  end
  subgraph Edge
    G[API gateway]
  end
  subgraph Application
    S[Order service]
  end
  subgraph Data
    D[(Order data)]
  end
  U -- TLS, customer token --> G
  G -- mutual TLS, service identity --> S
  S -- encrypted connection, least privilege role --> D
```

The example is an invented online shop. Label each flow that crosses a boundary with the controls on it.
