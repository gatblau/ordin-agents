# Run cost

Run cost is what the solution costs to keep running once built. It is shown only when the brief asks for it, always as a separate line from build cost, per period the brief names (per month or per year), and with its own range.

## Lines

| Line | What it covers | Inputs needed |
|---|---|---|
| Hosting | Compute, storage, network, environments, backup, licences for the platform. | The architect's hosting choice and the prices the inputs give. |
| AI usage | The cost of every AI-native feature, priced per accepted outcome (below). | The terms below, per feature. |
| Operating people | People who run, support and look after the solution. | Roles, time per period and the loaded cost the inputs give. |
| Fixed commitments | Reserved capacity, minimum spends, contracts that cannot be cancelled. | The commitments the inputs name, with their term. |

A line with no inputs gets a placeholder in square brackets (`[hosting price: not in the inputs]`) and a question naming who can supply it. It is never filled with a typical figure.

## AI usage: cost per accepted outcome

A token or call price measures the cheapest input. What the business buys is a finished piece of work that someone accepted and that turned out right. For each AI-native feature, run cost is the cost of one **accepted outcome** times the number of outcomes per period:

cost per accepted outcome =

1. **model cost:** cost per call × calls per attempt ÷ acceptance rate;
2. **plus review:** share of outcomes a person reviews × minutes per review × loaded cost per minute;
3. **plus escapes:** escape rate × cost to put one escape right;
4. **plus fixed cost per outcome:** evaluation runs, reserved capacity, logging and retention, spread over the outcomes in the period.

The terms:

- **Acceptance rate:** the share of attempts the consumer of the output accepts. It is judged by whoever uses the output, never by the team that built the feature. Failed attempts and retries still cost; dividing by the acceptance rate counts them.
- **Calls per attempt:** models that reason before answering bill that reasoning, so the cost of a task follows the tokens actually used and the price per token alone does not predict it. Use measured calls and tokens per attempt when the inputs give them.
- **Loaded cost per minute:** pay plus employer overheads, divided by working minutes. A bare hourly pay rate understates this line.
- **Escape rate:** the share of accepted outcomes later found to be wrong. It is often the largest term and the one with no invoice.
- **Fixed cost per outcome:** small per outcome, but commitments can outlast the use; record their term.

Rules:

- Every term comes from the inputs: a measurement, a pilot, a figure the brief gives. A term with no input is a placeholder and a question, and the line's total is not calculated until it is answered.
- Show all four terms, so a person can see which one dominates. Review and escapes often outweigh the model cost; say so when the figures show it.
- Reliability falls as tasks get longer and must succeed several times in a row; where the inputs measure success over repeated attempts, use that measure for the acceptance rate of tasks that must be right every time.
- Name the levers the figures point to (route work the feature handles badly to a person, set confidence thresholds against the cost of being wrong, review a sample once the sample size can be defended) as proposals for the architect and the product owner, never as decisions.
- A falling price per token belongs in the favourable scenario only (see `ranges-and-scenarios.md`).

## Questions that fill in the terms

When the inputs leave AI usage terms open, ask these, each naming who can answer:

1. What does one accepted outcome of this feature cost today, and who owns that figure?
2. What share of attempts does the consumer of the output accept?
3. How many minutes of a person's time does each outcome take to review, and at what loaded cost?
4. How many accepted outcomes later turned out wrong last period, and what did each cost to put right?
5. If the main provider raised its price or capped capacity, how long would a move take and who would approve it?
