# Zone-level requirements

Some requirements come from the zone model as a whole, and treat every threat at a boundary together. Each names the zones and boundary identifiers it applies to and the threats it treats, so it traces like any other requirement.

## Segmentation

- Each zone is separated from the others so that a flow the zone model denies cannot happen. One requirement per zone pair whose separation the threat model relies on.
- Elements of different tenants, or of different trust levels inside one zone, are separated as the threat model's boundaries say.

## Allowed and denied flows

- Only the flows the zone model allows cross between zones; every other flow is refused. Write this once per boundary, listing the allowed flows by identifier.
- A new flow across a boundary is added only through the change process the brief names, and triggers a re-run of the threat model.

## Inspection

- Traffic entering from the internet is inspected at the edge for the threats the model places there, before it reaches the application zone.
- Flows into the management zone are refused; flows out of it are recorded.

## Mutual authentication at boundaries

- Where a flow crosses a boundary between two services, each side authenticates the other before data moves.
- Where a flow crosses to a partner, the identity of the partner's endpoint is checked on every connection.

## Writing them

Zone-level requirements are written in the same catalogue entry format as the others, with `threats-treated` naming every threat at that boundary that the requirement helps to treat, and the boundary identifiers in the description.
