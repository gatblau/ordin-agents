---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:requirements:fpcount"
  name: Count function points
  description: "Counts unadjusted function points from a requirements catalogue, a feature list or a design, by IFPUG rules or by an early NESMA method chosen by the level of detail, per horizon or release, with every assumption listed."
  version: 0.1.0
  owner: gatblau
description: >
  Counts the functional size of a solution in unadjusted function points from a requirements
  catalogue, a feature list or a design: IFPUG function point analysis (ISO/IEC 20926) when the detail
  allows, or the NESMA indicative or estimated method when it does not. Classifies data functions
  (ILF, EIF) and transactions (EI, EO, EQ), rates their complexity, totals per horizon or release, and
  lists every assumption. Mentions COSMIC or SNAP when the brief calls for them. Trigger when the
  brief asks to size, count function points, measure scope or prepare an estimate's size. Do not
  trigger to turn a size into effort or cost (that is estimate), to compare a delivered slice with
  the model (that is calibrate), or to size technical work no user sees.
---

# Count function points

## Before you start

0. A Word, PowerPoint or other office file is read only through the Craft app for its format (WordCraft, DeckCraft, GridCraft), offered as an MCP server `craft_<app>`, using a tool that turns the format into Markdown or text; otherwise stop and say which file could not be read, as the system role describes. Never guess a file's contents.
1. Read the catalogue, feature list or design in full, with the capability map and the horizons or releases the brief names.
2. Settle the purpose and the boundary: what is being counted, for whom, and which users and other systems sit outside. With none in the brief, propose both and record them as assumptions. Every count states them.
3. Choose the method by the level of detail, as `references/early-counting.md` describes: a detailed IFPUG count when the fields and files of each function are known, the NESMA estimated method when the functions are known but not their fields, and the NESMA indicative method when only the data groups are known. Note the method the brief names; it wins.
4. Note each entry's `function-point-type` in the catalogue. It is a starting point to check, not a result to copy.
5. Stop and say so in one line when the inputs describe no function a user could see.

## Write it clean

Before writing the first sentence, read `references/write-clean.md` in the `humanise` skill's folder (beside its `SKILL.md` and `scan.py`) in full. It turns every one of the 59 patterns in `humanise`'s catalogue into a rule for writing, numbered as the catalogue and the scanner number them. Write the assumptions and notes to it from the first sentence, so that `humanise` finds nothing to change. Two of its rules are hard: no corrective antithesis (§9) and no dash outside a quotation (§14). Before the hand-over, make the reading checks listed at the end of the guide, because no scanner tests them.

## Procedure

1. Identify the data functions: each group of data a user would recognise. Classify each as an ILF (kept inside the boundary) or an EIF (read from a system outside it), as `references/ifpug-counting.md` describes. Count each once, however many entries use it.
2. Identify the transactions: each smallest process a user would call complete. Classify each by its main purpose as an EI, an EO or an EQ, as `references/ifpug-counting.md` describes.
3. For a detailed count, count the DETs and RETs of each data function and the DETs and FTRs of each transaction, and rate each low, average or high from the matrices in `references/ifpug-counting.md`. For an early count, apply the NESMA rules in `references/early-counting.md`.
4. Apply the weights and total the unadjusted function points, per function type and per horizon or release. A function used in two horizons is counted in the first only, and the second notes it.
5. Apply the pitfall checks in `references/count-sheet-and-pitfalls.md`: shared files counted once, technical functions left out, and interactions an AI agent starts classified by what crosses the boundary.
6. List every assumption the count rests on: the boundary, each classification that could go either way, each complexity rating made without full detail, and each entry left out with its reason.
7. Update each entry's `function-point-type` where the count found it wrong, and record the change and its reason.
8. When the brief calls for non-functional or real time size, say whether COSMIC or SNAP would fit, as `references/early-counting.md` describes, and leave that count to a person's decision.

## What it never does

- Applies the value adjustment factor to a count presented as an ISO count. Counts are unadjusted unless the brief asks for an adjusted figure, and then both are shown.
- Counts a technical function no user sees, such as a log, a cache or a retry, as a function point.
- Counts the same data group twice because several entries use it.
- Hides an assumption. A count without its assumptions is not handed over.
- Turns the count into effort, cost or a date. That is the `estimate` skill's work, with a costing model it is given.

## Before handing it over

Run `humanise` (`urn:ordin:default:skills:documents:humanise`) over the assumptions and notes, as the last step, with the register or voice sample the brief gives, if any. The count sheet's tables, figures and identifiers are not prose and are left alone. Text written to the guide should pass `humanise`'s check as written and come back unchanged; when a paragraph fails, `humanise` rewrites that paragraph only. If python3 is available, the check runs the skill's scanner on the file; resolve every hit, or say in the reply why one stays. When any paragraph was rewritten, check again that every figure, classification, identifier and assumption from before the pass is still there. A count that has not been through this step is not finished and is not handed over.

The reply says which way it went: passed as written, or which paragraphs were rewritten and for which patterns (by number).

## Output

A new file in the task's folder, `function-point-count.md` unless the brief names another, in the count sheet format of `references/count-sheet-and-pitfalls.md`: the purpose, boundary and method, one row per function with its entry identifiers, type, DETs, RETs or FTRs, rating and weight, totals per type and per horizon or release, the assumptions, and the corrections made to catalogue entries. The reply to Ordin names the file, gives the total unadjusted function points and the method, the totals per horizon or release, the count of assumptions, and the questions a person must answer, each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

### Hand-offs

The reply ends with a *Hand-offs* list: for each piece of work outside this skill, the kind of agent that should take it, the work, and the reason. When there is none, the list says "None". The usual entries are:

- **Software engineer:** a design detailed enough for a firmer count, when the brief needs one and only a feature list exists.
- **Architect:** where the boundary falls when the inputs leave it open, because that depends on which systems the solution includes.
- **Risk manager:** scope risks the count shows, such as a large share of functions counted on assumptions. The risk manager keeps the register; the analyst keeps none.
