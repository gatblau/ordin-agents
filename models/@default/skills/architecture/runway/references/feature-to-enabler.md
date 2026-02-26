# Mapping features to enablers

How to find the enablers each catalogue entry needs before it can be built.

## For each entry, earliest release first

1. Read the entry's description and acceptance criteria, and the capability it belongs to.
2. Ask what must exist for it to be built and accepted:
   - a service, data store or interface the design names but nobody has built;
   - an environment, pipeline or recovery capability;
   - a control from the security architecture;
   - something a constraint or obligation requires before go live;
   - a decision that has not been taken, which may need exploration first.
3. For each need, check whether a planned enabler already covers it. Reuse it and add the entry's identifier to what it unblocks. Add a new enabler only when none covers the need.
4. Record the need's source by identifier: the design section, ADR, constraint, obligation, target or control.

## Ordering

An enabler is planned in the release before the entries it unblocks, or in the same release when it is small enough to build first within it. When an enabler cannot be ready in time, record that, and put to a person whether to move the entry, split it, or accept a temporary approach that will be replaced. A temporary approach is recorded with the release that replaces it, because it is runway that will be thrown away.

## Example

An invented online shop. Catalogue entry `SHOP-ORD-004`, "Customers track their order status in real time", is in `H1`. It needs an event stream for order changes (architecture enabler, `ENB-002`) and a push channel to the browser (architecture enabler, `ENB-003`). `SHOP-ORD-011`, "Partners receive order updates", is in `H2` and needs the same event stream, so `ENB-002` unblocks both entries and stays in `H1`.
