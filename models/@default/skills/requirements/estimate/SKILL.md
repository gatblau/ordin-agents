---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:requirements:estimate"
  name: Estimate from a count
  description: "Turns a function point count into an effort and cost estimate with an accuracy range, using only the costing model it is given, with run cost as a separate line when asked. With no costing model it stops and asks."
  version: 0.1.0
  owner: gatblau
description: >
  Turns a function point count into an estimate of effort and cost, per horizon or release, using
  only the costing model the inputs give (cost or hours per function point, by type or release).
  States an accuracy range that fits the detail of the inputs, uses three-point estimates and
  reference classes when the inputs support them, shows run cost (hosting, AI usage priced per
  accepted outcome, operating people) as a separate line when asked, and shows how the estimate moves
  with its top assumptions. If no costing model is in the inputs, it stops and asks, and never
  supplies a rate. Trigger when the brief asks to estimate, cost, budget or price a catalogue, a
  count or a release, or to show run cost. Do not trigger to count function points (that is
  fpcount), to compare a delivered slice with the model (that is calibrate), or to set a price or a
  budget (a person decides).
---

# Estimate from a count

## Before you start

0. A Word, PowerPoint or other office file is read only through the Craft app for its format (WordCraft, DeckCraft, GridCraft), offered as an MCP server `craft_<app>`, using a tool that turns the format into Markdown or text; otherwise stop and say which file could not be read, as the system role describes. Never guess a file's contents.
1. Read the function point count in full, with its method, boundary and assumptions. With no count, stop and say that the `fpcount` skill (`urn:ordin:default:skills:requirements:fpcount`) runs first.
2. Find the costing model in the inputs: a rate per function point (hours or cost), by type, by horizon or release, or as one figure, with its currency and the date it was set. A rate quoted in a calibration record a person accepted counts as given.
3. **If no costing model is in the inputs, stop.** Write no estimate and no figure. Ask the person, in plain language, for the rate per function point and its unit, who set it, and whether it differs by type or release, and say what stays blocked until they answer. Never supply a rate, a typical figure or an industry average, not even as an example.
4. When run cost is asked for, find the inputs for each of its lines as `references/run-cost.md` describes. A line with no input is not estimated: it gets a placeholder and a question.
5. Note the stage of the inputs (wish list, feature list, catalogue, design) and the range the brief sets for it, if any.

## Write it clean

Before writing the first sentence, read `references/write-clean.md` in the `humanise` skill's folder (beside its `SKILL.md` and `scan.py`) in full. It turns every one of the 59 patterns in `humanise`'s catalogue into a rule for writing, numbered as the catalogue and the scanner number them. Write the estimate's narrative and questions to it from the first sentence, so that `humanise` finds nothing to change. Two of its rules are hard: no corrective antithesis (§9) and no dash outside a quotation (§14). Before the hand-over, make the reading checks listed at the end of the guide, because no scanner tests them.

## Procedure

1. Apply the costing model to the count, as `references/applying-a-costing-model.md` describes: by type or release when the model splits that way, otherwise to the total. Show the arithmetic per line.
2. Choose the accuracy range for the stage of the inputs, as `references/ranges-and-scenarios.md` describes, and state the low, likely and high figure for every total. A brief's range wins over the default.
3. When the inputs give optimistic, likely and pessimistic figures for an assumption, give a three-point estimate as `references/ranges-and-scenarios.md` describes. When they give delivered results from similar work, compare with that reference class and say where the estimate sits in it.
4. When run cost is asked for, estimate each line as `references/run-cost.md` describes and show run cost as a separate line from build cost, per period the brief names. AI usage is priced per accepted outcome, never per token or per call alone.
5. Name the top assumptions (at least three when there are that many) and show how each total moves when each assumption moves by the amount the inputs give, as `references/ranges-and-scenarios.md` describes. A falling unit price for compute or AI usage is a favourable scenario, never the base case.
6. List every assumption, including those carried from the count, and every input the estimate used, with its source and date.
7. Record each risk to the estimate the inputs show (a large share of the count on assumptions, a rate set long ago, a provider price that could change) and add it to the hand-offs for the risk manager.

## What it never does

- Supplies a cost rate, a productivity figure, a salary, a token price or any other rate the inputs do not give. With no costing model it stops and asks.
- States a single figure without its range.
- Mixes run cost into build cost.
- Assumes a unit price will keep falling to make the base case work.
- Sets a budget, a price or a commitment. It proposes; a person decides.
- Keeps a cost rate, a productivity figure or a costing model in memory.

## Before handing it over

Run `humanise` (`urn:ordin:default:skills:documents:humanise`) over the estimate's narrative, assumptions and questions, as the last step, with the register or voice sample the brief gives, if any. Tables, figures and identifiers are not prose and are left alone. Text written to the guide should pass `humanise`'s check as written and come back unchanged; when a paragraph fails, `humanise` rewrites that paragraph only. If python3 is available, the check runs the skill's scanner on the file; resolve every hit, or say in the reply why one stays. When any paragraph was rewritten, check again that every figure, range, rate, source and assumption from before the pass is still there. An estimate that has not been through this step is not finished and is not handed over.

The reply says which way it went: passed as written, or which paragraphs were rewritten and for which patterns (by number).

## Output

A new file in the task's folder, `estimate.md` unless the brief names another, holding the count and costing model used with their sources, the build estimate per horizon or release with its range and arithmetic, the run cost as a separate line per period when asked, the sensitivity table, the scenarios, and the assumptions. When the estimate stopped for want of a costing model, no file is written and the reply holds only the question. The reply to Ordin names the file, gives each total as low, likely and high, says what stage of input the range reflects, and lists the decisions a person must make, each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

### Hand-offs

The reply ends with a *Hand-offs* list: for each piece of work outside this skill, the kind of agent that should take it, the work, and the reason. When there is none, the list says "None". The usual entries are:

- **Architect:** hosting choices, the choice of AI provider and model, and how easily the solution could move to another provider, which drive run cost. The architect makes them; the estimate uses them once made.
- **Software engineer:** a design detailed enough for a firmer count and a narrower range, when the brief needs one.
- **Risk manager:** the estimate's risks: assumptions with the widest effect, rates that may be out of date, and dependence on one provider's price or capacity. The risk manager keeps the register; the analyst keeps none.
- **Document agent:** a business case or a budget paper written from the estimate, when the brief asks for one.
