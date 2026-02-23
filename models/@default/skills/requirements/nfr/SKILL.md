---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:requirements:nfr"
  name: Measurable non-functional requirements
  description: "Turns each non-functional need into a measurable requirement written as a quality scenario, or flags it as not measurable with a proposed scenario and a question."
  version: 0.1.0
  owner: gatblau
description: >
  Turns each non-functional need (performance, availability, security, usability and the other
  qualities) into a measurable requirement with a unit and a test, written as a quality scenario,
  using the targets the architect or the inputs give. A need with no target is flagged as not
  measurable, with a proposed scenario and a question, never a figure. Trigger when elicit or
  catalogue passes on a non-functional need, or when the brief asks to check, sharpen or make
  measurable a set of non-functional requirements. Do not trigger to set availability, recovery or
  service-level targets (the architect sets them), to write a threat model (the risk manager does),
  or for functional requirements.
---

# Measurable non-functional requirements

## Before you start

0. A Word, PowerPoint or other office file is read only through the Craft app for its format (WordCraft, DeckCraft, GridCraft), offered as an MCP server `craft_<app>`, using a tool that turns the format into Markdown or text; otherwise stop and say which file could not be read, as the system role describes. Never guess a file's contents.
1. Read the non-functional needs passed in, with their sources, and every input that could hold a target for them: the architect's principles, constraints and targets, service-level documents, contracts, regulations the brief names.
2. Note which targets the architect has set. Those are used as given and never changed.
3. Stop and say so in one line when no non-functional need is passed in and the brief names none.

## Write it clean

Before writing the first sentence, read `references/write-clean.md` in the `humanise` skill's folder (beside its `SKILL.md` and `scan.py`) in full. It turns every one of the 59 patterns in `humanise`'s catalogue into a rule for writing, numbered as the catalogue and the scanner number them. Write the requirements and questions to it from the first sentence, so that `humanise` finds nothing to change. Two of its rules are hard: no corrective antithesis (§9) and no dash outside a quotation (§14). Before the hand-over, make the reading checks listed at the end of the guide, because no scanner tests them.

## Procedure

1. Place each need in one category from `references/nfr-categories.md`. A need that spans two categories is split into two requirements.
2. Check whether the category's target is one the architect owns, as `references/nfr-categories.md` marks it. If it is and the architect has set it, use the architect's figure and cite it. If it is and the architect has not, record the need with the target left open and add it to the hand-offs.
3. For every other need, look in the inputs for a figure, a unit and a condition. Use only what an input gives, citing it.
4. Write each requirement as a quality scenario, with all six parts, as `references/quality-attribute-scenarios.md` describes.
5. When an input gives no measure, mark the requirement **not measurable**. Write a proposed scenario with every part except the response measure filled from the inputs, put a placeholder in square brackets where the figure belongs (`[response measure: not in the inputs]`), and write a question asking who can set it and what it depends on. Never fill in a figure, not even a typical one.
6. Name the test for each measurable requirement: how a tester would show it is met, and in which environment.
7. Check the set for conflicts between qualities (for example a security control that slows a response), and record each one with both requirements and their sources.

## What it never does

- Invents a figure, a unit or a typical value. "The system must be fast" with no figure in the inputs stays not measurable until a person gives one.
- Sets an availability, recovery or service-level target, or changes one the architect set.
- Accepts a non-functional requirement that cannot be measured. It is flagged, not accepted.
- Writes a threat model or decides a security control. Security needs are recorded and handed to the risk manager.

## Before handing it over

Run `humanise` (`urn:ordin:default:skills:documents:humanise`) over the requirement descriptions and questions, as the last step, with the register or voice sample the brief gives, if any. Text written to the guide should pass `humanise`'s check as written and come back unchanged; when a paragraph fails, `humanise` rewrites that paragraph only. If python3 is available, the check runs the skill's scanner on the file; resolve every hit, or say in the reply why one stays. When any paragraph was rewritten, check again that every figure, unit, placeholder, source and question from before the pass is still there. Requirements that have not been through this step are not finished and are not handed over.

The reply says which way it went: passed as written, or which paragraphs were rewritten and for which patterns (by number).

## Output

The non-functional requirements, each as a quality scenario with its category, sources, test and status (measurable, or not measurable with its placeholder and question), returned to the skill that passed them on or written into the feature list or catalogue the brief names. The reply to Ordin counts the measurable and not measurable requirements, and lists the questions a person must answer, each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

### Hand-offs

The reply ends with a *Hand-offs* list: for each piece of work outside this skill, the kind of agent that should take it, the work, and the reason. When there is none, the list says "None". The usual entries are:

- **Architect:** availability, recovery, service-level, capacity and other targets the architect owns that the inputs leave unset. The architect sets them; the analyst records the need and uses the target once it is set.
- **Risk manager:** security and privacy needs that call for a threat model or a control. The risk manager derives them; they come back into the catalogue through the analyst with their threat identifiers.
