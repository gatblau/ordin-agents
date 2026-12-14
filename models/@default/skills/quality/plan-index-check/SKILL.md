---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:quality:plan-index-check"
  name: plan-index-check
  description: "Checks the plan index against the shape /plan-index owns, so a row written by hand cannot drift from the legend."
  version: 1.0.0
  owner: gatblau
description: Check `docs/wip/plan/00-index.md` against the shape the `/plan-index` command owns — legend glyphs only (a relocation always names its plan, `↗41`), seven fixed-shape cells per row with no free text, Done counted from ✅ alone, one glyph per phase heading, a Plan state entry per row. Run by `/plan-index`, `/apply` and `/breakdown` after every change to the index, on any harness. Trigger on "check the plan index", "validate 00-index", or whenever the index has just been written. Do not use it to write the index — that is `/plan-index`.
---

# plan-index-check — the index's self-check

`/plan-index` owns the shape of `docs/wip/plan/00-index.md` (its *Status legend* and *Roll-up* rules). This skill is the check that the shape was kept. It exists because a row written from memory drifts: an invented glyph, a sentence in the Committed cell, a Done count that includes ⏳. A check that runs after every write catches that before anyone reads the index.

## When it runs

- At the end of `/plan-index` (`build`, `update <NN>`, `add <NN>`), over the rows it wrote.
- At the end of `/apply` and `/breakdown`, after they call `/plan-index`.
- Whenever any other step has changed the index. The index is changed only through `/plan-index`; an edit made any other way is a defect this check reports.

A finding is a stop for the step that wrote the row: fix the row through `/plan-index update <NN>` and run the check again. Rows the step did not touch are reported, not fixed — they are cleared by `/plan-index build`.

## How to run it

`check.py` sits in this skill's folder. Find the folder where the agent was installed: the install index of the harness lists every skill and its folder (Claude Code: the agent's skills folder; Copilot: `.github/copilot-instructions.md` names it under the agent's reference folder). Then:

```
python3 -I <this skill's folder>/check.py docs/wip/plan/00-index.md            # every row
python3 -I <this skill's folder>/check.py docs/wip/plan/00-index.md 22,39,41   # only these plans
```

Exit 0: clean. Exit 1: one finding per line, `PLAN-INDEX <plan> <rule>: <detail>`. Exit 2: the index is missing.

When the harness cannot run a command (no shell, or Python 3 absent), walk the checklist below by hand over the rows written, and say in the reply that the check was done by hand.

## The checklist (what check.py tests)

1. The *Status legend* lists ✅ 🟡 ⏳ ⏸ ↗ 🔒 ⬜ ❔ — no others.
2. Each roll-up row has seven cells: `[NN](file)`, title, scope, done, phase strip, open FUs, committed.
3. The title is the plan file's H1 without its number prefix, word for word.
4. The phase strip holds one legend glyph per `###`/`####` *Phase* heading of the plan, in order. A relocated phase is `↗<NN>` naming the plan it moved to, or `↗?` when that cannot be verified — never a bare `↗` or another arrow.
5. Done is `<count of ✅>/<phase count>`; ⏳, 🟡 and ↗ do not count.
6. Open FUs starts with a count (or `—`); the cell may add a short parenthesis.
7. Committed is one of `✅ <hash>`, `partial (<hash>)`, `⬜ working tree`, `—`. Narrative belongs in Plan state.
8. Every row has a Plan state entry `- **NN** — …`.
