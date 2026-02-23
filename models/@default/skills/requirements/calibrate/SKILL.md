---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:requirements:calibrate"
  name: Calibrate the costing model
  description: "Compares the measured effort and cost of a delivered slice, and the function points it delivered, with what the costing model predicted, writes a calibration record, says when the sample is too small to trust, and proposes an updated model for a person to accept."
  version: 0.1.0
  owner: gatblau
description: >
  Calibrates a costing model from measured delivery: takes the actual effort and cost of a
  delivered slice (people time, AI compute, rework), counts the function points it actually
  delivered, works out the measured productivity, compares it with the model, and writes a
  calibration record. Says when the sample is too small to trust, and proposes an updated model for a
  person to accept. Trigger when the brief asks to calibrate, check an estimate against actuals,
  measure productivity, or update a costing model after a delivery. Do not trigger to estimate future
  work (that is estimate), to count a catalogue that has not been delivered (that is fpcount), or to
  change the costing model itself (a person accepts it).
---

# Calibrate the costing model

## Before you start

0. A Word, PowerPoint or other office file is read only through the Craft app for its format (WordCraft, DeckCraft, GridCraft), offered as an MCP server `craft_<app>`, using a tool that turns the format into Markdown or text; otherwise stop and say which file could not be read, as the system role describes. Never guess a file's contents.
1. Read the costing model in use, the estimate made for the slice, and the slice's measured delivery data: time records, cost reports, AI usage reports, defect and rework records. If one cannot be read, stop and say which.
2. Read what the slice delivered: the catalogue entries released, the design if there is one, and the earlier count.
3. Stop and say so when there is no measured data: a calibration rests on measurements, never on recollection or estimates. Ask for the records named in `references/measuring-delivery.md`, and say what stays blocked.
4. Stop and say so when there is no costing model to calibrate against, and offer to record the measured productivity as a first figure for a person to accept as a model.

## Write it clean

Before writing the first sentence, read `references/write-clean.md` in the `humanise` skill's folder (beside its `SKILL.md` and `scan.py`) in full. It turns every one of the 59 patterns in `humanise`'s catalogue into a rule for writing, numbered as the catalogue and the scanner number them. Write the record's findings and questions to it from the first sentence, so that `humanise` finds nothing to change. Two of its rules are hard: no corrective antithesis (§9) and no dash outside a quotation (§14). Before the hand-over, make the reading checks listed at the end of the guide, because no scanner tests them.

## Procedure

1. Total the measured effort and cost of the slice by the categories in `references/measuring-delivery.md`: people time, AI compute, rework, and for AI-native features the review and escape terms. Record what each figure came from and what it leaves out.
2. Count the function points the slice actually delivered, by the IFPUG rules the `fpcount` skill uses (`urn:ordin:default:skills:requirements:fpcount`), against what was released. Re-count against the design when one exists, for a firmer figure.
3. Work out the measured productivity (hours or cost per function point delivered), by type or release when the model splits that way.
4. Compare it with the model and with the estimate: the difference in each figure, and the share of it explained by scope change, rework and assumptions that proved wrong, as `references/measuring-delivery.md` describes.
5. Judge whether the sample can be trusted, by the tests in `references/calibration-record.md`. When it cannot, say so plainly, record the figures, and propose no change to the model.
6. When it can, propose an updated model: the new rate, its range, and the evidence. The proposal is for a person to accept; until they do, the old model stays in use.
7. When a firmer estimate is asked for, pass the new count and the proposed model to the `estimate` skill (`urn:ordin:default:skills:requirements:estimate`), marked as depending on the person's acceptance.
8. Write the calibration record in the format `references/calibration-record.md` gives.

## What it never does

- Fills a missing measurement with an estimate, a typical figure or a recollection.
- Changes the costing model. It proposes; a person accepts.
- Proposes a new rate from a sample the tests show is too small to trust.
- Keeps a cost rate, a productivity figure or a costing model in memory. The record lives in the task's folder only.
- Names a person's or a team's productivity as a judgement of their work. The record measures the model, not the people.

## Before handing it over

Run `humanise` (`urn:ordin:default:skills:documents:humanise`) over the record's findings, reasons and questions, as the last step, with the register or voice sample the brief gives, if any. Tables, figures and identifiers are not prose and are left alone. Text written to the guide should pass `humanise`'s check as written and come back unchanged; when a paragraph fails, `humanise` rewrites that paragraph only. If python3 is available, the check runs the skill's scanner on the file; resolve every hit, or say in the reply why one stays. When any paragraph was rewritten, check again that every figure, rate, count, source and date from before the pass is still there. A record that has not been through this step is not finished and is not handed over.

The reply says which way it went: passed as written, or which paragraphs were rewritten and for which patterns (by number).

## Output

A new file in the task's folder, `calibration-record.md` unless the brief names another, in the format `references/calibration-record.md` gives. The reply to Ordin names the file, gives the measured productivity against the model's rate, says whether the sample can be trusted and why, states the proposed model or that none is proposed, and lists the decisions a person must make (above all whether to accept the proposed model), each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

### Hand-offs

The reply ends with a *Hand-offs* list: for each piece of work outside this skill, the kind of agent that should take it, the work, and the reason. When there is none, the list says "None". The usual entries are:

- **Software engineer:** a design of what was delivered, when none exists and the re-count needs one.
- **Risk manager:** a large gap between estimate and actual, or measurements missing from delivery records, as delivery risks for the register. The risk manager keeps the register; the analyst keeps none.
- **Architect:** AI usage terms (acceptance rate, review time, escapes) far from what the design assumed, because they may call for a change in how the feature routes or checks its work.
