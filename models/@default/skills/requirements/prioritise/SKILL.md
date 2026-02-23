---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:requirements:prioritise"
  name: Propose priorities and horizons
  description: "Proposes a priority and a delivery horizon for every catalogue entry, with reasons, using the method the brief names or MoSCoW and three horizons by default. A person decides."
  version: 0.1.0
  owner: gatblau
description: >
  Proposes a priority and a delivery horizon or release for every entry in a requirements catalogue,
  each with a reason, using the method the brief names (MoSCoW by default) and the brief's horizons
  (minimum viable product, target product and enhanced product by default). Uses Kano, WSJF and cost
  of delay, RICE, value against effort, dependency ordering and the regulatory floor to explain a
  proposal when the brief asks or the evidence calls for it. Trigger when the brief asks to
  prioritise, rank, slice into releases, plan horizons or define a minimum viable product for a
  catalogue or feature list. Do not trigger to build or merge the catalogue (that is catalogue), to
  size it (that is fpcount), or to decide a priority (a person decides).
---

# Propose priorities and horizons

## Before you start

0. A Word, PowerPoint or other office file is read only through the Craft app for its format (WordCraft, DeckCraft, GridCraft), offered as an MCP server `craft_<app>`, using a tool that turns the format into Markdown or text; otherwise stop and say which file could not be read, as the system role describes. Never guess a file's contents.
1. Read the catalogue or feature list in full, with the capability map, the principles and constraints, the regulatory obligations the brief or the architect names, and any decisions people have already made on priority.
2. Note the method the brief names, its horizons or releases, and any limit it sets on the share of effort for Musts. They win over the defaults in `references/`. With no method, use MoSCoW; with no horizons, use the three defaults; with no limit, say that none was given and propose one as an open question.
3. Note every priority a person has already confirmed. Those are kept as decided and never changed.
4. When the brief asks for value or effort to rank by, note where each figure comes from. A size from the `fpcount` skill may serve as effort; a value comes only from an input or a person.
5. Stop and say so in one line when there are no entries to prioritise.

## Write it clean

Before writing the first sentence, read `references/write-clean.md` in the `humanise` skill's folder (beside its `SKILL.md` and `scan.py`) in full. It turns every one of the 59 patterns in `humanise`'s catalogue into a rule for writing, numbered as the catalogue and the scanner number them. Write the reasons and questions to it from the first sentence, so that `humanise` finds nothing to change. Two of its rules are hard: no corrective antithesis (§9) and no dash outside a quotation (§14). Before the hand-over, make the reading checks listed at the end of the guide, because no scanner tests them.

## Procedure

1. Mark the regulatory floor first: every entry a law, a regulation or a contract in the inputs requires for launch. These are proposed Must, with the obligation named as the reason.
2. Find the main journeys the inputs describe, and the thinnest end to end slice of each that a real user could complete, as `references/moscow-and-horizons.md` describes. The entries those slices need are proposed Must in the first horizon.
3. Propose a priority for every other entry by the method's rules in `references/moscow-and-horizons.md`, with a one sentence reason drawn from the inputs. A Must needs a reason that shows it is a legal, safety or launch blocker; any other reason makes it a Should at most.
4. Check the Musts against the share of effort the brief allows, using sizes when they exist. When the Musts exceed it, say by how much, and list the Musts with the weakest reasons as candidates to move down; never move them without a person's decision.
5. Order the entries by dependency. An entry is never placed in an earlier horizon than an entry it depends on; when a priority would force that, record it as a conflict.
6. Propose a horizon or release for every entry, with a reason.
7. When the brief asks, or two proposals are hard to separate, explain them with a supporting method from `references/supporting-methods.md`. Name the method, show its inputs and where each came from, and leave a score blank when an input gives no figure for it.
8. Record every entry whose priority a person must settle (a disputed Must, a conflict, an Observed behaviour, a choice between options) as a decision, in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

## What it never does

- Decides a priority or a horizon. Every one stays "proposed" until a person confirms it, and a confirmed one is never changed.
- Proposes Must for an entry without a legal, safety or launch reason, or for an Observed behaviour a person has not confirmed as required.
- Gives a Gaps item a priority. A Gaps item is an open question, not an entry.
- Invents a value, a cost of delay, a reach or a confidence figure to fill a score.
- Places an entry before an entry it depends on.

## Before handing it over

Run `humanise` (`urn:ordin:default:skills:documents:humanise`) over the reasons, explanations and decisions, as the last step, with the register or voice sample the brief gives, if any. Text written to the guide should pass `humanise`'s check as written and come back unchanged; when a paragraph fails, `humanise` rewrites that paragraph only. If python3 is available, the check runs the skill's scanner on the file; resolve every hit, or say in the reply why one stays. When any paragraph was rewritten, check again that every identifier, priority, horizon, score and source from before the pass is still there. A proposal that has not been through this step is not finished and is not handed over.

The reply says which way it went: passed as written, or which paragraphs were rewritten and for which patterns (by number).

## Output

The catalogue's `priority` and `horizon` fields filled as proposals with reasons, written back into the catalogue file the brief names, plus a horizon plan in the task's folder, `horizon-plan.md` unless the brief names another, listing each horizon's entries, the slices behind the first horizon, the dependency order, the share of effort taken by Musts, and any supporting method's scores. The reply to Ordin counts the entries per priority and per horizon, says whether the Musts fit the share allowed, and lists the decisions a person must make, each in plain language with the options, the trade-off, a recommendation with its reasons, and what stays blocked until it is decided.

### Hand-offs

The reply ends with a *Hand-offs* list: for each piece of work outside this skill, the kind of agent that should take it, the work, and the reason. When there is none, the list says "None". The usual entries are:

- **Architect:** confirming the regulatory obligations behind the regulatory floor, and technical dependencies that change the order of horizons.
- **Risk manager:** delivery risks the plan shows, such as a first horizon that depends on an unconfirmed obligation. The risk manager keeps the register; the analyst keeps none.
- **Document agent:** a roadmap or release plan written for a board or a wider audience, when the brief asks for one.
