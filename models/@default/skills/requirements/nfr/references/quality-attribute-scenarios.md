# Quality scenarios

Every non-functional requirement is written as a scenario with six parts. The form is the quality attribute scenario used in software architecture practice; the wording here is our own.

| Part | Question it answers |
|---|---|
| Source | Who or what causes the event? |
| Stimulus | What happens? |
| Environment | Under what conditions: normal load, peak, during maintenance, after a failure? |
| Artefact | Which part of the solution is affected? |
| Response | What the solution does. |
| Response measure | How the response is measured, with a figure and a unit. |

A scenario with all six parts filled from the inputs is **measurable**. A scenario whose response measure is missing is **not measurable**: the measure is a placeholder in square brackets and the requirement carries a question.

## From a vague need to a scenario

1. Find the quality the need is about, using the categories in `nfr-categories.md`.
2. Find the event: what someone does or what happens to the solution when the quality matters.
3. Find the conditions from the inputs: the load, the time of day, the state of the solution.
4. Find the measure in the inputs. Cite it. If there is none, leave the placeholder.
5. Name the test: what a tester does, in which environment, to show the measure is met.

## Worked examples

An invented online shop. The inputs say "the site must be fast at checkout" and give no figure.

| Part | Content |
|---|---|
| Source | A signed-in customer |
| Stimulus | Confirms payment at checkout |
| Environment | [load: not in the inputs] |
| Artefact | Checkout |
| Response | The order confirmation page is shown |
| Response measure | [response time and percentile: not in the inputs] |

Status: **not measurable**. Question for the product owner: "How long may a customer wait for the order confirmation after paying, and at how many orders a minute? The answer sets the performance test and may change the design; until it is answered, checkout performance cannot be tested or sized."

The same shop, where the inputs say "the brief, section 3: 95 per cent of confirmations within 2 seconds at 300 orders a minute".

| Part | Content |
|---|---|
| Source | A signed-in customer |
| Stimulus | Confirms payment at checkout |
| Environment | 300 orders a minute |
| Artefact | Checkout |
| Response | The order confirmation page is shown |
| Response measure | 95 per cent within 2 seconds (brief, section 3) |

Status: **measurable**. Test: a load test at 300 orders a minute in the test environment, measuring the time from payment confirmation to the confirmation page.

## Rules

- Every figure in a scenario has a source. A figure without one is removed and replaced by a placeholder.
- One scenario per measure. A need with two measures becomes two scenarios.
- A scenario never names a design ("using a cache"); that is the architect's choice.
- For categories the architect owns, the response measure is the architect's figure, cited, or a placeholder with a hand-off.
