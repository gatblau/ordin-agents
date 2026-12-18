# ordin-agents

The agents that ship inside Ordin. Ordin bundles this repository at a pinned commit, so the agents
are there without being installed.

## Agents

| Agent | Identifier | Status |
|---|---|---|
| Ordin, the coordinator | `urn:ordin:default:workspaces:coordinator` | Draft 0.1.0 |
| The document agent: summarises, compares, drafts and humanises documents | `urn:ordin:default:workspaces:document-agent` | Draft 0.1.0 |
| The requirements analyst: capability maps, requirements catalogues, priorities, function point counts and estimates | `urn:ordin:default:workspaces:requirements-analyst` | Draft 0.1.0 |
| The architect: principles, constraints, regulatory compliance, targets, decision records, conformance checks, resilience, security, runway and platform options | `urn:ordin:default:workspaces:architect` | Draft 0.1.0 |
| The risk manager: identifies, assesses and quantifies risks, models threats, derives security requirements and keeps the risk register | `urn:ordin:default:workspaces:risk-manager` | Draft 0.1.0 |
| Software engineer (CSPA-431): design, spec, plan and apply, with drift checks between design, spec and code | `urn:ordin:default:workspaces:cspa-431` | 1.0.0 |
| The agent builder: interviews the person about their work and builds, reviews, fixes, imports or improves agents from it | `urn:ordin:default:workspaces:agent-builder` | 1.0.0; used with Ordin's `authoring` switch |
| The builder reviewer: judges the agent builder's drafts against the published criteria and changes nothing | `urn:ordin:default:workspaces:builder-reviewer` | 1.0.0; used with Ordin's `authoring` switch |
| Deep Research: searches the web, reads the pages, and writes a report or knowledge article with linked sources | `urn:ordin:deep-research:workspaces:deep-research` | 1.0.0 |
| The agent maker | `urn:ordin:default:workspaces:advisor` | Not included; comes with Ordin's `authoring` switch |

```
models/@default/
  workspaces/coordinator/   workspace-profile.yaml, system-role.md
  workspaces/document-agent/ workspace-profile.yaml, system-role.md
  workspaces/cspa-431/      workspace-profile.yaml, system-role.md
  workspaces/requirements-analyst/ workspace-profile.yaml, system-role.md
  workspaces/architect/     workspace-profile.yaml, system-role.md
  workspaces/risk-manager/  workspace-profile.yaml, system-role.md
  workspaces/agent-builder/ workspace-profile.yaml, system-role.md
  workspaces/builder-reviewer/ workspace-profile.yaml, system-role.md
  skills/agent-builder/     start, interview, build (the agent builder's), judge (the builder reviewer's)
  skills/documents/         summarise, compare, draft, humanise (with its scanner, scan.py)
  skills/requirements/      capmap, elicit, nfr, ai-usecase, catalogue, prioritise, fpcount, estimate, calibrate
  skills/architecture/      principles, constraints, compliance, drivers, adr, conformance, resilience, security,
                            runway, platform
  skills/risk/              identify, assess, threatmodel, secreqs, quantify (with its simulator, simulate.py,
                            and a sample input), register
  skills/                   analysis, documentation, quality, release, schema, sync: the CSPA-431 skills
  commands/                 the CSPA-431 slash commands: intent, lifecycle, sync
  commands/requirements/    the requirements analyst's seven commands, one per skill except nfr and ai-usecase
  commands/architecture/    the architect's ten commands, one per skill
  commands/risk/            the risk manager's six commands, one per skill
  capabilities/             the CSPA-431 capabilities
  practice-packs/           stack, testing, architecture, database, library, documentation
  context-resources/        the CSPA glossary, the agent-anatomy vocabulary, the requirements glossary
                            and the requirements catalogue schema; the architecture glossary, the compliance
                            method, the well-architected lens and three optional cloud provider references;
                            the risk glossary and the default risk scales
  rules/                    working-modes orchestrator, layer rules, the nine operating modes, control loops: plan-centric, cspa, review-only
  overlays/                 language: en-GB, en-US, fr, es; style: plain-language, concise, exec-brief,
                            regulatory-precise, teaching; source-workflow: five branching strategies
  memories/documents/       the document agent's memory part: what it keeps from what it reads
  memories/requirements/    the requirements analyst's memory part: decisions and open questions
  memories/architecture/    the architect's memory part: decisions and open questions
  memories/risk/            the risk manager's memory part: decisions and open questions
  vocabulary/               category, audience-role, loop-strategy, rule-subvariant, pack-class, memory-content-class
  evals/                    the evaluations the publish gate names; evals/risk/ holds the risk manager's
tools/ordin-harness/        checks that run Ordin's own code against this repository
```

## Rules for changing this repository

- An identifier is `urn:ordin:default:<kind-dir>:...`. No other prefix is read.
- A reference must name a part in this repository. Ordin's bundled catalogue reads nothing else.
- A vocabulary term must be in `models/@default/vocabulary/`. `rule-subvariant.yaml` must stay:
  without it Ordin refuses the layer rules and the orchestrator.
