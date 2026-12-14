---
apiVersion: ai.enterprise/v1
kind: control-loop
metadata:
  id: "urn:ordin:default:rules:control-loops:review-only"
  name: Review-only control loop
  description: "A read-and-judge control loop for a role that changes nothing: observe, review, and report or stop."
  version: 1.0.0
  owner: gatblau
# The loop of the builder reviewer: it reads drafts and gives verdicts, and has no mode that
# authors, reconciles, edits or runs anything. `modes` must be a subset of the referencing
# workspace's allowedOperatingModes.
#
# `tool-iterative`: the agent iterates until it asks for no further tool.
#
# There is no `transitions` and no `entry`: the within-iteration graph is derived from the modes'
# own exit conditions and the start node is the referencing workspace's `defaultMode`.
strategy: tool-iterative
trigger: human-pulled
modes:
  - "urn:ordin:default:rules:modes:observe-mode"
  - "urn:ordin:default:rules:modes:review-mode"
  - "urn:ordin:default:rules:modes:explain-mode"
  - "urn:ordin:default:rules:modes:escalate-mode"
---

# Review-only control loop

The control loop for a role that judges work and never changes it, such as the builder reviewer. It has no **Infer**, **Plan**, **Sync**, **Patch** or **Execute** mode, so the role cannot author, reconcile, edit or run anything; a step that would need one is a stop, routed to Escalate.

## Sequence

- **Observe** reads what is to be judged.
- **Review** judges it against the criteria it was given and records the verdicts.
- **Explain** ends the step with a short account; **Escalate** stops when judging is not possible.

The legal moves within one iteration are derived from the modes' own exit conditions intersected with this loop's `modes`; this file names no edge.
