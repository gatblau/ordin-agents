# Architecturally significant requirements

How to tell which catalogue entries are architecture drivers. Drivers are a small share of the catalogue; most entries can be met by any reasonable design.

## The tests

An entry is architecturally significant when any of these holds, and the reason names which one:

| Test | Question to ask | Example |
|---|---|---|
| Structure | Would meeting it change how the solution is split into parts, or how the parts talk? | Bookings must still be taken while the payment provider is down. |
| Quality | Does it set or imply a level of availability, speed, load, recovery or security that a simple design would miss? | Search results within one second for ten thousand users at once. |
| Platform | Would it rule out a hosting model, a region, a product or a provider? | Records stay in the customer's own country. |
| Cost | Would meeting it change the run cost by more than the budget allows for one change? | Every request kept for seven years. |
| Reversibility | Would getting it wrong be expensive to undo once built on? | Each tenant's data is kept apart from every other tenant's. |
| Breadth | Does it touch most capabilities at once? | Every action an agent takes is approved by a person first. |

## How to record a driver

For each significant entry, write its catalogue identifier exactly as the catalogue gives it, its title, the tests it meets and a one sentence reason. Regulatory constraints and principles can also be drivers; name them by their identifiers (`CON-<NNN>`, `P-<NN>`).

An entry whose quality need has no figure is still a driver. It goes on to a scenario and a target, and its missing figure is proposed as `targets.md` describes.
