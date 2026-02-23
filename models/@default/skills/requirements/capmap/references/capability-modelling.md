# Capability modelling

Rules for deciding what is a capability, how to name it, and how to check a level is sound. Apply them in order to every candidate.

## What a capability is

A capability is something the business is able to do, stated without saying how, by whom or with which system. It stays stable while the processes, teams and applications behind it change.

| Candidate | Is it a capability? | Test |
|---|---|---|
| "Order management" | Yes | It names an ability. It would still exist if the order system were replaced. |
| "Place order process" | No, a process | It names a sequence of steps. Record it as evidence for "Order management". |
| "Order service" or a product name | No, an application | It names something that realises a capability. Map it to the capability it serves. |
| "Fulfilment team" | No, an organisation unit | It names who does the work. Teams change without the ability changing. |
| "Checkout redesign" | No, a project | It names a piece of change work. It may improve a capability; it is not one. |

When a candidate fails a test, keep it in the working notes with the capability it points to, because it is evidence for that capability.

## Levels

- **L1.** The broadest areas of the business, usually between six and fifteen for a whole organisation and fewer for one product area. Each L1 answers "what kind of thing does the business do here?"
- **L2.** The main abilities inside one L1, usually three to ten for each L1.
- **L3.** Finer abilities inside one L2, drawn only where an input gives that detail or the brief asks for it.

A capability sits at one level, under one parent. A capability that seems to belong under two parents is either two capabilities or is placed too low; split it or raise it, and record the choice.

## Naming

- A noun phrase in the business's own words: "Customer onboarding", "Payment collection", "Stock replenishment".
- No verbs in the imperative ("Manage orders"), no application or vendor names, no team names, no project names.
- One name per capability. Other names the inputs use are kept as aliases, each with its source.
- The same pattern at the same level: when most L2 names read "<thing> <ability>", a lone name in another form is reworded to match.
- A name is short enough to read on a map, usually two to four words.

## Mutually exclusive and collectively exhaustive

Run both checks at every level, inside each parent.

**Mutually exclusive.** For each pair of siblings, ask whether one piece of business work could sit in both. If it could, the boundary is unclear. Either sharpen the two descriptions so the work has one home, or record the overlap as an open question with the work that falls in both.

**Collectively exhaustive.** For each parent, list the work the inputs describe under it and check that every item has a child to sit in. Work with no home is either a missing capability (when an input supports it) or an open question (when none does). Never add a capability only so the level looks complete.

## Signs the map has gone wrong

- More than about fifteen L1s: some are probably L2s.
- An L1 with a single L2: the L2 is probably the L1 itself, or the split is not finished.
- Names that repeat an application's menu: the map is describing a system, not the business.
- Capabilities that differ only by channel ("Online ordering", "Phone ordering"): channel is usually an attribute, not a capability.
