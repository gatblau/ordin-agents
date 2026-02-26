# Run cost model

How to model what the solution costs to run, and the layout of `run-cost-model.md`. The model shows how cost is built up and what it grows with. It never invents a price.

## Where figures come from

- A unit cost, a discount or a committed spend comes only from the inputs, such as a price list, a contract or a bill, and each one cites its source and date.
- Every other price is marked **Price to check** with the provider's pricing calculator, which the loaded provider reference names, or with the provider's current price list when none is loaded. No number stands in for it, and a rough guess counts as a number.
- Volumes, such as transactions a month or stored data, come from the targets or the inputs. A missing volume is an assumption with its reasoning and a question, as the `drivers` skill writes one.
- A recalled price is never used. It goes in a question, with where it was recalled from.

## Cost units

Choose the unit the inputs care about, and use the same one throughout:

- per deployment, for solutions run as separate copies;
- per user or per tenant, for shared solutions;
- per transaction, order or message, where cost follows use.

## Cost drivers

For each option, list what makes it cost more:

| Driver | Examples |
|---|---|
| Compute time | Requests, running hours, memory size |
| Storage | Data kept, copies across zones or regions, backups and their retention |
| Data movement | Traffic between zones and regions, and out to the internet |
| Requests and messages | Calls to a gateway, messages through a queue or bus |
| Fixed capacity | Machines, reserved capacity, minimum sizes, support plans |
| Recovery | The second region or standby the resilience strategy needs |
| Operations | Monitoring, logging and tracing volumes |

Say which costs are fixed, paid whether the system is used or not, and which grow with use, and how the recovery strategy and the isolation model change both.

## Tagging

Name the tags every resource carries so cost can be measured per unit: at least the environment, the capability, the owning team and, where costs are split, the tenant or jurisdiction. This is cost allocation, part of the practice of managing cloud spend (often called FinOps). The provider reference names the provider's term for tags and its cost reports.

## Layout of `run-cost-model.md`

1. **Scope and sources.** The options costed, the inputs each figure came from with its date, and the provider reference used, if any.
2. **Units and volumes.** The cost unit, and the volumes per period, each with its source or marked as an assumption.
3. **One table per option.** Rows are cost drivers; columns are the driver, the volume, the unit cost (from the inputs with its source, or **Price to check**), and fixed or growing.
4. **Cost per unit,** worked only from figures that came from the inputs. Where any price is still to check, the total says so and is not given as a number.
5. **Tagging.** The tags and who owns each.
6. **Open questions,** each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.
