---
apiVersion: ai.enterprise/v1
kind: skill
metadata:
  id: "urn:ordin:default:skills:agent-builder:start"
  name: Recommend one thing to do
  description: "Looks at what the person has and wants and recommends exactly one operation, with its reason, or asks the one question that decides it."
  version: 1.0.0
  owner: gatblau
description: >
  Recommends the one operation that fits: an interview, a build, a skill, a review, a fix, an
  import or an improvement. Trigger at the start of the conversation and whenever the person is
  unsure what to do next. It writes and runs nothing.
---

# Recommend one thing to do

Look at what the person has and what they want, then recommend exactly one of these, with a one-sentence reason, or ask the single question that decides between two of them:

| They have | They want | Recommend |
|---|---|---|
| Nothing written down | An agent for their work | An interview about the role |
| Nothing written down | Help with one recurring task | An interview about the duty |
| A confirmed description | An agent | Build |
| A confirmed duty description | One skill, alone or added to an agent | Build skill, or add skill |
| An agent | To know whether it is good | Review |
| An agent with known problems | Them repaired, keeping what it says | Fix |
| An agent in another layout | It in Ordin | Import |
| An agent and feedback on it | The feedback acted on | Improve |

Start nothing until the person agrees. Run nothing and write nothing in this step.
