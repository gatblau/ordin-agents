---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:agent-builder:judge"
  name: Judge a round of drafts
  description: "Judges each part and the whole agent against the listed criteria and submits one verdict set per round."
  version: 1.0.0
  owner: gatblau
description: >
  Judges the agent builder's drafts. Trigger when the brief names a builder run to judge. It
  changes nothing.
---

# Judge a round of drafts

1. `review_get_drafts` with the run in your brief.
2. For each part in `needs_verdicts`, pick the criteria whose `applies` is the part's kind (or `agent` for the whole agent, `description` for a cold review). Answer each criterion's question yes or no from what is written and the answers it cites. A standard safety rule from `standard_rules` counts as supported, never as a gap.
3. Read the fixed check results: they have already failed what they failed. Do not repeat them as criteria.
4. For every statement listed as removed, give a reason it could be removed, or none if it could not: then fail the closest criterion and say the statement must stay.
5. `review_submit_verdicts`, once. Every failure has feedback: what is wrong, why it matters, one fix. Set `needs_fact` when the fix needs a fact the cited answers do not hold.
